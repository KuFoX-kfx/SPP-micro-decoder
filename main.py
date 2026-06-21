import h5py

with h5py.File('file.spp', 'r') as f:
    def print_structure(name, obj):
        if isinstance(obj, h5py.Dataset):
            try:
                data = obj[()]
                text = bytes(data).decode('utf-8', errors='replace')
                
                if name.endswith('.json') or name.endswith('.ini'):
                    import json
                    try:
                        parsed = json.loads(text)
                        text = json.dumps(parsed, indent=2, ensure_ascii=False)
                        print(f"\n{'='*60}")
                        print(f"[JSON] {name}")
                        print('='*60)
                        print(text[:2000])  # fisrt 2000 symbols
                        if len(text) > 2000:
                            print(f"... (and {len(text)-2000} synbols)")
                    except json.JSONDecodeError:
                        print(f"\n[INI/text] {name}")
                        print(text[:500])
                else:
                    print(f"{name} -> Dataset ({obj.dtype}, shape={obj.shape})")
            except Exception:
                print(f"{name} -> Dataset (binary, {obj.dtype})")
        else:
            print(f"{name} -> {type(obj).__name__}")

    f.visititems(print_structure)