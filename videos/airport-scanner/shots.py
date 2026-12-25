import shots1
for m in ('shots2','shots3','shots4','shots5'):
    try: __import__(m)
    except ModuleNotFoundError as e:
        if e.name!=m: raise
