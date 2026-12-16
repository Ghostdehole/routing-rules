"""Extract facts from the Ministry's two different APP notice layouts, never domains."""
import io
import re

PACKAGE = re.compile(r'[A-Za-z][A-Za-z0-9_]*(?:\.[A-Za-z][A-Za-z0-9_]*)+')
ISSUES = {
    'window-redirect': '乱跳转', 'window-close': '无法关闭|关闭按钮',
    'privacy': '收集个人信息|使用个人信息|提供个人信息|隐私政策',
    'permissions': '索取权限', 'autostart': '自启动', 'targeted-push': '定向推送',
    'disclosure': '明示|公示|使用说明', 'renewal': '自动续费', 'download': '下载',
}


def pdf_tables(data):
    import pdfplumber
    pages = []
    if not data.startswith(b'%PDF-') or len(data) > 8 * 1024**2:
        raise ValueError('Unexpected attachment')
    with pdfplumber.open(io.BytesIO(data)) as pdf:
        if not 1 <= len(pdf.pages) <= 36:
            raise ValueError('Unexpected number of pages')
        for page in pdf.pages:
            rows = [[''.join((c or '').split()) for c in row]
                    for table in page.extract_tables() for row in table]
            if not rows or len(rows) > 256:
                raise ValueError('Unrecognized page')
            pages.append(rows)
            page.close()
    return pages


def compact_rows(pages, family):
    """Keep serial numbers and page citations. A row may continue on the next page."""
    widths = {6} if family == 'rights' else {4, 5}
    records, variant = [], None
    for number, rows in enumerate(pages, 1):
        rows = [row.copy() for row in rows]
        for i, cells in enumerate(rows):
            if len(cells) not in widths or any(len(s) > 450 for s in cells):
                raise ValueError('Unexpected notice table')
            if cells[0] == '序号':
                if '名称' not in cells[1]:
                    raise ValueError('Unexpected notice header')
                if family == 'fraud':
                    variant = {'所属企业':'company', '包名':'identity', '处置措施':'disposition'}.get(cells[-1])
                else:
                    variant = 'rights' if cells[-1] == '所涉问题' else None
                if not variant:
                    raise ValueError('Unknown columns')
                continue
            if not any(cells):
                continue
            # Text centred vertically beside a two-line cell can put its first
            # half directly ABOVE the serial number in the disposition table.
            if (len(cells) == 5 and not cells[0] and i+1 < len(rows) and
                    len(rows[i+1]) == 5 and rows[i+1][0].isdigit()):
                for col in (2, 3):
                    if cells[col] and not rows[i+1][col]:
                        rows[i+1][col], cells[col] = cells[col], ''
            if cells[0]:
                if not re.fullmatch('[1-9][0-9]{0,3}', cells[0]) or not variant:
                    raise ValueError('Missing serial number or header')
                records.append((variant, number, cells.copy()))
            elif records and len(cells) == len(records[-1][2]):
                base = records[-1][2]
                # Blank continuation lines in the disposition table include merged
                # action labels. Do not assign one company's action to a neighbour.
                for col in range(1, len(cells) - int(len(cells) == 5)):
                    base[col] += cells[col]
            else:
                raise ValueError('Orphan continuation row')
    return records


def facts(pages, family, batches):
    if family not in ('rights','fraud') or not batches:
        raise ValueError('Unknown notice family')
    result = []
    batch_idx, counter, disposed = -1, 0, False
    for variant, page, cells in compact_rows(pages, family):
        n = int(cells[0])
        if n == 1:
            if disposed:
                raise ValueError('Unexpected table after disposition')
            disposed = variant == 'disposition'
            if not disposed:
                batch_idx += 1
            counter = 0
        counter += 1
        if (counter != n or not 0 <= batch_idx < len(batches) or
                disposed != (variant == 'disposition') or not cells[1]):
            raise ValueError('Incomplete or reordered notice')
        row = dict(batch=batches[batch_idx], number=n, page=page, name=cells[1],
                   kind='disposition' if disposed else family)
        company = cells[3] if variant == 'company' else cells[2]
        # Do not republish personal names, contact details or icons.
        if re.fullmatch(r'[^<>@/]{2,100}(?:公司|集团|银行|研究院|合作社|中心)',company):
            row['company'] = company
        if family == 'rights':
            if cells[4] not in ('','/','—','——'):
                row['version'] = cells[4]
            row['issues'] = sorted(k for k, rx in ISSUES.items() if re.search(rx, cells[5])) or ['review']
            row['product'] = ('sdk' if 'SDK' in cells[1].upper() else
                              'mini-program' if '小程序' in cells[3] else 'app')
        elif variant != 'company':
            identifier = cells[3]
            if PACKAGE.fullmatch(identifier) and len(identifier) <= 150:
                row['android'] = identifier
            elif re.fullmatch(r'APPID[：:][0-9]{5,16}', identifier):
                row['store_id'] = identifier[6:]
            elif identifier not in ('','——','—','-','/'):
                raise ValueError('Unknown identifier type')
        result.append(row)
    if batch_idx + 1 != len(batches) or not result or len(result)>1200:
        raise ValueError('Unexpected number of batches or entries')
    return result
