import os

for root, dirs, files in os.walk('.'):
    if 'data_output' in root:
        continue
    for f in files:
        if f.endswith('.py'):
            p = os.path.join(root, f)
            try:
                data = open(p, encoding='utf-8').read()
            except Exception as e:
                print(f'ERROR READING {p}: {e}')
                continue
            for i, ch in enumerate(data):
                if ord(ch) > 0xFFFF:
                    print(f'{p}: char U+{ord(ch):04X} at pos {i}')
                    break
print('--- scan selesai ---')
