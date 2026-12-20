import subprocess, sys
ref = sys.argv[1] if len(sys.argv) > 1 else 'HEAD'
files = ['articles/ikhtiyar-hawd-almatbakh.html',
         'articles/khazanat-alhammam-muqawamat-alrutuba.html',
         'articles/maqasat-adawat-sihhiya.html']
for f in files:
    t = subprocess.run(['git', 'show', ref + ':' + f], capture_output=True, text=True).stdout
    loc = open(f, encoding='utf-8').read()
    print(f, '| ' + ref + ':', t.count('صورة توضيحية'), '| disk:', loc.count('صورة توضيحية'))
