# check.py から Python 3.9 で呼ばれ、問題のコードを1つ実行する。
#   python3.9 -I -X utf8 runner.py run  <code.py>   … 実行して標準出力を出す（例外は「例外: 型名」の行）
#   python3.9 -I -X utf8 runner.py syntax <code.py> … 文法だけ確かめる（OK か「行:内容」）
# 安全のため、作業フォルダ（一時フォルダ）の外への書き込み・削除・通信・外部プログラムの起動を監査フックで止める。
import os, sys

mode, path = sys.argv[1], sys.argv[2]
src = open(path, encoding='utf-8').read()
if mode == 'syntax':
    try:
        compile(src, 'code', 'exec')
        print('OK')
    except SyntaxError as e:
        print(f'{e.lineno}:{e.msg}')
    sys.exit(0)

HOME = os.path.realpath(os.getcwd())
BLOCK = ('socket.', 'subprocess.', 'os.system', 'os.exec', 'os.spawn', 'os.posix_spawn', 'os.startfile', 'os.kill',
         'os.remove', 'os.rmdir', 'os.rename', 'os.unlink', 'os.chmod', 'os.chdir', 'shutil.', 'urllib.', 'http.',
         'ftplib.', 'smtplib.', 'webbrowser.', 'ctypes.', 'winreg.', 'msvcrt.', 'sqlite3.connect')
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC

def inside(p):
    try: return os.path.realpath(os.path.join(HOME, os.fsdecode(p))).startswith(HOME + os.sep)
    except Exception: return False

def hook(ev, args):
    if ev == 'open':
        p, m, flags = (list(args) + [None, None, None])[:3]
        writing = (isinstance(m, str) and any(c in m for c in 'wax+')) or (isinstance(flags, int) and flags & WRITE_FLAGS)
        if writing and p is not None and not isinstance(p, int) and not inside(p):
            raise PermissionError('検査中は一時フォルダの外に書き込めません')
    elif any(ev.startswith(b) for b in BLOCK):
        raise PermissionError(f'検査中は使えない操作: {ev}')

class Track:  # 最後に書いた文字が改行かを覚え、「例外:」の行が前の出力にくっつかないようにする
    def __init__(self, f): self.f, self.last = f, '\n'
    def write(self, t):
        if t: self.last = t[-1]
        return self.f.write(t)
    def __getattr__(self, k): return getattr(self.f, k)
sys.stdout = Track(sys.stdout)
def mark(t):
    sys.stdout.write(('' if sys.stdout.last == '\n' else '\n') + t + '\n')

ns = {'__name__': '__main__', '__builtins__': __builtins__}
try:
    code = compile(src, 'q.py', 'exec')
except SyntaxError:
    print('例外: SyntaxError'); sys.exit(0)
sys.addaudithook(hook)
try:
    exec(code, ns)
except SystemExit as e:
    mark(f'終了: {e.code}')
except BaseException as e:
    mark(f'例外: {type(e).__name__}')
