#%% 
import os
from pathlib import Path

#%%
script_path: Path = Path(__file__).resolve()
print(f'\n Caminho deste script:{script_path}')

root_path: Path = script_path.parent.parent
print(f'\n Caminho da pasta raiz:{root_path}')

#%%
subpastas: list[str] = ['bin', 'data', 'docs', 'results', 'tests']

for pasta in subpastas:
  pasta_path: Path = root_path / pasta
  pasta_nao_existe: bool = not pasta_path.exists()

  if pasta_nao_existe:
    try:
      os.mkdir(pasta_path)
    except BaseException as e:
      print(f'\n Erro na criação da pasta:{e}') 
    else:
      print(f'\n Pasta criada com sucesso:{pasta_path}')
  else:
    continue