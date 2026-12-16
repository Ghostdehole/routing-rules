"""Only this subprocess needs the pinned PDF dependency."""
import sys
if __name__ == '__main__':
    if sys.platform.startswith('linux'):
        import resource
        resource.setrlimit(resource.RLIMIT_AS,(768*1024**2,)*2)
        resource.setrlimit(resource.RLIMIT_CPU,(18,)*2)
    from .miit import encode
    from .miit_tables import facts,pdf_tables
    rows = facts(pdf_tables(sys.stdin.buffer.read(8*1024**2+1)),sys.argv[1],list(map(int,sys.argv[2:])))
    sys.stdout.buffer.write(encode(rows).encode('utf8'))
