"""Validate candidate policies or compare a pinned release and its matching client feeds."""
import argparse
from collections import Counter
from pathlib import Path
import re
import subprocess
import tempfile

from routing_rules.clients.feeds import compact, digest, read, write
from routing_rules.mainland.compare import compare, compare_groups
from routing_rules.mainland.directory import observe
from routing_rules.mainland.education import overview
from routing_rules.education.report import render as render_universities
from routing_rules.education.verify import audit_routes
from routing_rules.mainland.evidence import corroborate
from routing_rules.mainland.policy import (GOVERNMENT_FILES as FILES, Replay, business_checks,
                                           government_samples, public_summary, replay, summarize, test_proposals)
from routing_rules.mainland.sources import decompile_all, inventory, load_release, official
from routing_rules.mainland.unmapped import breakdown, replay_literals
from routing_rules.core.sources import ROOT

DATA = ROOT / "government"
LINEAGE = {
    "domain": {
        "v2fly/dlc": ["SagerNet/sing-geosite", "Loyalsoldier/v2ray-rules-dat (shared portion)"],
        "felixonmars/dnsmasq-china-list": ["accelerated-domains.china.conf", "apple.china.conf",
                                          "google.china.conf"],
    },
    "ip": {
        "gaoyifan/china-operator-ip": ["china.txt", "china6.txt", "Loyalsoldier/geoip (CN BGP)"],
        "MaxMind via Dreamacro": ["SagerNet/sing-geoip"],
        "misakaio/chnroutes2": ["chnroutes.txt"],
    },
    "policy": "No voting. Shared ancestry and unknown provenance cannot establish independence.",
}


def group_stats(groups):
    counts = Counter(s["status"] for s in groups.values())
    return {"total": len(groups), "compared": counts["compared"],
            "unmapped": sorted(k for k, s in groups.items() if s["status"] == "unmapped"),
            "unsupported": sorted(k for k, s in groups.items() if s["status"] == "unsupported")}


def validate_candidate(canonical, compiler=None):
    """Block a bad candidate without downloading data or querying any sample hosts."""
    engine = Replay(canonical)
    _, _, subjects = government_samples(DATA)
    hosts = {s["host"] for s in subjects if s["host"]}
    failures = []
    for host in sorted(hosts):
        for ads in (True, False):
            rule, action = engine.choose(host, ads=ads)
            if action != "direct":
                failures.append(f"{host} (ads={ads}, {rule}/{action})")
    checks = business_checks(engine)
    failures.extend(f"{r['host']} ({r['rule']}/{r['action']})" for r in checks if not r["ok"])
    uni = overview(canonical, engine)
    home = uni["homepages"]
    if not home["distinct_hosts"] or home["review"]:
        failures.append(f"university homepages: {home['direct']}/{home['distinct_hosts']}")
    if failures or not hosts or not checks:
        raise ValueError("Mainland candidate regression: " + ", ".join(failures[:20]))
    routes = audit_routes(canonical, engine, compiler)
    print(f"Verified {len(hosts)} public hosts with ads on and off, {len(checks)} routing cases, "
          f"{home['direct']} homepage hosts across {home['schools_checked']}/{uni['schools']} schools")
    print(f"Verified {routes['public_hosts']} distinct education hosts under both ad modes, "
          f"{routes['scoped_references']} scoped service references, {routes['ipv4_cidrs']} IPv4 and "
          f"{routes['ipv6_cidrs']} IPv6 prefixes, {routes['compiled_assets']} compiled assets")


def references(items, locks, names):
    """Use only archive-verified hashes and links to the exact commit in the inventory."""
    result = {}
    for repo, group in items.items():
        for name in sorted(group.keys() & set(names)):
            row = group[name]
            rev = locks[repo]["commit"]
            url = f"https://raw.githubusercontent.com/{repo}/{rev}/{name}"
            if row["commit"] != rev or row.get("url", url) != url or name in result:
                raise ValueError("Ambiguous or mismatched SRS link")
            result[name] = {"source": repo, "commit": rev, "path": name, "url": url,
                            "git_blob_sha1": row["git_blob_sha1"], "size": row["size"],
                            "sha256": locks[repo]["selected_sha256"][name]}
    if set(result) != set(names):
        raise ValueError("Incomplete official SRS references")
    return result


def summary(lock, report, coverage):
    groups, cn = report["counts"], report["cn"]
    sections = coverage["summary"]
    window = sections["department"]["scope"]
    checks = coverage["checks"]
    evidence = report["corroboration"]
    lines = ["# 中国大陆分流验证报告", "",
             f"正式版 `{lock['canonical_tag']}` · 订阅 `{lock['feed_tag']}`", "",
             "通过域名回放核对默认策略，直连计数要求广告过滤开启和关闭时均直连。后续 IP 匹配和设备自选节点仍可能改变出口。", "",
             "## 政务、公共服务与行业样本", "",
             "| 样本 | 记录 | 去重主机 | 直连记录 | 待复核 | 主机未知 |", "|---|---:|---:|---:|---:|---:|"]
    for label, key in (("地方窗口", "region"), ("部门窗口及候选", "department"),
                       ("公共服务", "services"), ("国内行业", "industry"), ("以上小计", "public"),
                       ("单列城市", "cities"), ("合计", "all")):
        item = sections[key]
        lines.append(f"| {label} | {item['records']} | {item['distinct_hosts']} | {item['direct']} | {item['review']} | {item['unknown']} |")
    lines.extend(["", f"部门台账含 {window.get('service', 0)} 个服务入口及 {window.get('portal', 0)} 个门户候选。"
                  f"公共服务及行业样本合计涉及 {len(sections['sectors'])} 类。", "",
                  public_summary(sections), "",
                  f"地方及部门导航复核状态为 `{coverage['navigation']['status']}`。"
                  "目录不可用时保留原始样本，不推断撤站。机关名单和业务办理覆盖分开统计。", "",
                  "本次不验证登录、支付、应用内请求或专属 IPv4、IPv6 归属。"])
    lines.append("")
    for source, state in coverage["navigation"].get("sources", {}).items():
        changes = sum(len(state[k]) for k in ("added", "removed", "changed"))
        note = "本次未获取" if state["observed"] is None else f"观察到 {state['observed']} 项，差异 {changes} 项"
        label = {"region-nav": "地方导航", "department-nav": "部门导航"}[source]
        lines.append(f"- {label}　{state['status']}，{note}")
    for row in coverage["records"]:
        if row["status"] == "unknown":
            lines.append("- 主机未知　记录 " + row["id"])
        elif row["status"] != "covered":
            lines.append(f"- 待复核　`{row['host']}`　首个匹配 `{row['rule']}`，引用 {len(row['citations'])} 条")
    for case in coverage["hypotheses"]:
        lines.append(f"- 精确主机回归　`{case['host']}`　首个匹配 `{case['rule']}`，动作 `{case['baseline']}`，"
                     f"{case['negative_tests']} 项精确匹配边界反例通过")
    lines += ["", f"业务回归用例通过 {sum(c['ok'] for c in checks)}/{len(checks)}。"
              f"felixonmars 三表去重后命中 {evidence['matched_hosts']}/{evidence['hosts']} 个主机。"]
    for check in checks:
        if not check["ok"]:
            lines.append(f"- 需调查　`{check['host']}`　预期 {check['expected']}/{check['expected_action']}，"
                         f"实际 {check['rule']}/{check['action']}")
    uni = coverage["universities"]
    home, counts = uni["homepages"], uni["services"]["official"]
    lines += ["", "## 高校官网与校园服务", "",
              f"名册共 {uni['schools']} 所。公开资料明确列出 {counts['documented']} 所的官网，"
              f"另有 {counts['corroborated']} 所经目录交叉佐证，{counts['candidate_only']} 所只有候选，"
              f"{counts['unverified']} 所尚未核实。", "",
              f"可复核官网的学校共 {home['schools_checked']} 所，其中 {home['schools_all_direct']} 所的受测官网全部命中直连。"
              f"共 {home['distinct_hosts']} 个去重主机（含 {home['suffix_apexes']} 个声明后缀的根域），"
              f"直连 {home['direct']} 个。未测试登录或校内业务。"]
    if "routes" in uni:
        audit = uni["routes"]
        lines += ["", f"官网、图书馆、教务和在线学习合计 {audit['public_hosts']} 个去重主机。"
                  f"两种广告设置共通过 {audit['with_and_without_ads']} 次策略回放。"
                  f"校域覆盖依据 {audit['scoped_references']} 条，七项都有证据的学校共 {audit['all_required']} 所。", "",
                  f"已比对 {audit['compiled_assets']} 份编译成品。{audit['ipv4_cidrs']} 项 IPv4 和 "
                  f"{audit['ipv6_cidrs']} 项 IPv6 的全部地址均被直连范围覆盖，未与美区范围重叠。", "",
                  f"仅有候选的 {counts['candidate_only']} 所学校涉及 {audit['candidate_hosts']} 个去重主机，"
                  f"其中 {audit['candidate_also_official']} 个同时是其他学校有依据的官网。"
                  f"两种设置下均直连的有 {audit['candidate_already_direct']} 个，"
                  f"其余 {audit['candidate_other']} 个涉及 {audit['candidate_other_schools']} 所学校。"
                  "命中直连不计入学校归属证据。"]
    lines += ["", "## SagerNet 双向比对", "",
              f"校验并解码 {groups['total']} 份 SRS，{groups['compared']} 份有对应项，可作结构比较。"
              "格式不同、正则和共享上游都会影响解释，不能将差异数量视为错分数量。", ""]
    for label, key in (("缺少对应标签或属性", "unmapped"), ("暂不支持", "unsupported")):
        missing = groups[key]
        lines.append((f"- {label} {len(missing)} 份 " + "、".join(f"`{x}`" for x in missing[:30])).rstrip())
    gaps = report["unmapped_coverage"]
    if gaps:
        lines += ["", "| 未映射属性组 | 表达式 | 父组已覆盖 | 广告组已覆盖 | 两者均覆盖 | 未能证明 |",
                  "|---|---:|---:|---:|---:|---:|"]
        for name, item in list(gaps.items())[:30]:
            ref = report["official_references"][name]
            lines.append(f"| [`{name}`]({ref['url']}) | {item['total']} | {item['parent_proven']} | {item['ads_proven']} "
                         f"| {item['both_proven']} | {item['inconclusive']} |")
        witnesses = report["unmapped_replay"]
        files = {r["sha256"] for r in report["official_references"].values()}
        lines += ["", f"未映射组按 SHA-256 去重后共有 {len(files)} 份官方文件。组名链接指向核对过的提交。"
                  "每组内去重，各组之间可能重复。父组与广告组按字面与域名后缀分别比对。"
                  "父组覆盖不代表广告拦截，未能证明的项也不能直接判为漏分。", "",
                  f"跨组去重得到 {witnesses['distinct_witnesses']} 个域名代表样本。"
                  f"打开广告规则后，{witnesses['ads_on'].get('reject', 0)} 个样本命中拒绝出站；"
                  f"切换广告开关后，{witnesses['first_match_changed']} 个样本的首条匹配或动作发生变化。"
                  f"{witnesses['opaque_expressions']} 条非字面表达式不生成样本。"
                  "每个后缀仅取一个例子，未验证应用内实际拦截。"]
    lines += ["", "| CN 比较维度 | 交集 | 仅本仓库 | 仅 SagerNet |", "|---|---:|---:|---:|"]
    for label, key in (("域名表达式", "domains"), ("IPv4 地址", "ipv4"), ("IPv6 地址", "ipv6")):
        fmt = [f"{int(cn[key][k]):,}" for k in ("common", "canonical_only", "official_only")]
        lines.append(f"| {label} | " + " | ".join(fmt) + " |")
    bgp = evidence["ipv4"]
    lines += ["", f"Misaka IPv4 观测同时收录的本仓库独有地址为 {bgp['canonical_only_in_misaka']:,} 个，"
              f"SagerNet 独有地址为 {bgp['official_only_in_misaka']:,} 个。"
              "该项只反映路由观测重合，不外推至 IPv6。", "",
              "逐组结果、公开证据链接与版本锁定记录见本次运行的附件。原始差集只在本地生成。", ""]
    return "\n".join(lines)


def run(base, binary, offline=False, refresh=False, staged=False):
    if offline and refresh:
        raise ValueError("Offline mode prohibits directory refresh")
    binary = Path(binary).resolve(strict=True)
    version = subprocess.check_output([str(binary), "version"], timeout=12).decode().splitlines()[0]
    if not re.fullmatch(r"sing-box version 1\.14\.7", version.strip()):
        raise ValueError("Expected pinned sing-box 1.14.7")
    inputs, output = base / "inputs", base / "report"
    # A staged build has not switched the stable branch. Never mix it with 'latest'.
    index, manifest = load_release(inputs, offline or staged)
    _, items = inventory(inputs, index)
    names = {n for group in items.values() for n in group}
    locks, binaries = official(inputs, index, offline, names)
    docs = decompile_all(inputs, binaries, binary)
    canonical = inputs / "canonical"
    cn = compare(canonical, docs["geosite-cn.srs"], docs["geoip-cn.srs"], base / "local-only")
    groups = compare_groups(canonical, docs)
    groups["geosite-cn.srs"] = {"status": "compared", **cn["domains"]}
    groups["geoip-cn.srs"] = {"status": "compared", "ipv4": cn["ipv4"], "ipv6": cn["ipv6"]}
    if set(groups) != names or len(groups) != sum(r["verified_files"] for r in locks.values()):
        raise ValueError("Incomplete official group comparison")
    windows, hypotheses, subjects = government_samples(DATA)
    hosts = sorted({s["host"] for s in subjects if s["host"]})
    evidence, hits = corroborate(inputs, docs, hosts, offline)
    engine = Replay(canonical)
    universities = overview(canonical, engine)
    universities["routes"] = audit_routes(canonical, engine, binary)
    with tempfile.TemporaryDirectory() as scratch:
        path = Path(scratch) / "cn.srs"
        path.write_bytes(binaries["geosite-cn.srs"])
        records, checks = replay(engine, subjects, path, binary, hits)
    navigation = observe(windows) if refresh else {"status": "not_requested"}
    lock = {"schema": 1, "canonical_tag": index["canonical_tag"], "feed_tag": index["feed_tag"],
            "compiler": version, "compiler_sha256": digest(binary),
            "canonical_checksums_sha256": digest(canonical / "SHA256SUMS"),
            "feed_checksums_sha256": index["data_checksums_sha256"],
            "inputs": manifest["sources"], "official": locks, "lineage": LINEAGE,
            "government": {f: digest(DATA / f) for f in FILES},
            "corroboration": evidence["sources"]}
    gaps = breakdown(canonical, docs, groups)
    counts = group_stats(groups)
    report = {"schema": 1, "mode": "staged" if staged else "observation", "canonical_tag": index["canonical_tag"],
              "feed_tag": index["feed_tag"], "cn": cn, "groups": groups,
              "counts": counts, "corroboration": evidence,
              "official_references": references(items, locks, counts["unmapped"]),
              "unmapped_coverage": gaps, "unmapped_replay": replay_literals(docs, gaps, engine)}
    coverage = {"schema": 1, "canonical_tag": index["canonical_tag"], "feed_tag": index["feed_tag"],
                "scope": "Offline domain replay plus range checks for explicitly sourced university IPs. No observed egress or login.",
                "summary": summarize(records), "navigation": navigation, "universities": universities,
                "records": records, "checks": checks, "hypotheses": test_proposals(records, hypotheses)}
    for name, obj in (("source-lock.json", lock), ("source-diff.json", report), ("gov-coverage.json", coverage)):
        write(output / name, compact(obj) + "\n")
    write(output / "gov-coverage.md", summary(lock, report, coverage))
    write(output / "universities-coverage.html", render_universities(
        read(canonical / "universities-coverage.json"), universities["routes"], index["canonical_tag"]))
    names = ["source-lock.json", "source-diff.json", "gov-coverage.json", "gov-coverage.md", "universities-coverage.html"]
    write(output / "SHA256SUMS", "".join(f"{digest(output/name)}  {name}\n" for name in names))
    print("Verified:", index["canonical_tag"], report["counts"], coverage["summary"]["all"])
    if (report["counts"]["unsupported"] or not all(c["ok"] for c in checks)
            or (staged and (coverage["summary"]["all"]["review"] or universities["homepages"]["review"]))):
        raise ValueError("Unsupported group or changed business invariant. Inspect the diagnostic report.")


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    mode = args.add_mutually_exclusive_group(required=True)
    mode.add_argument("--sing-box")
    mode.add_argument("--check-candidate", type=Path)
    args.add_argument("--candidate-compiler", type=Path)
    args.add_argument("--staged", action="store_true")
    args.add_argument("--offline", action="store_true")
    args.add_argument("--refresh-directory", action="store_true")
    options = args.parse_args()
    if options.check_candidate:
        if options.offline or options.staged or options.refresh_directory:
            args.error("--check-candidate is a standalone offline check")
        validate_candidate(options.check_candidate, options.candidate_compiler)
    else:
        if options.candidate_compiler:
            args.error("--candidate-compiler requires --check-candidate")
        run(ROOT / ".cache/mainland", options.sing_box, options.offline, options.refresh_directory, options.staged)
