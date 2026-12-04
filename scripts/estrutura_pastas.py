#%% 
import os

#%%
# caminho da pasta atual
path_wd: str = os.getcwd()
print(path_wd)

nome_wd: str = path_wd.split('\\').pop()

if nome_wd != 'scripts':
  raise NotADirectoryError

#please, I want the script to identify which folder it is in
#I'm having trouble with path strings

diretorio_root: str = path_wd.removesuffix(nome_wd)
path_diretorio_root: str = os.path.abspath(diretorio_root)

nomes_diretorios_app: list[str] = ['bin', 'data', 'tests', 'results', 'docs']

arquivos_diretorio_root: list[str] = os.listdir()

#%%
for nome_dir in nomes_diretorios_app:
  pasta_ja_existe = arquivos_diretorio_root.count(nome_dir) > 0
  print(f'Nome dir: {nome_dir}')
  
  if pasta_ja_existe:
    pass
  else:
    path_nome_dir = os.path.join(path_diretorio_root, nome_dir)
    os.mkdir(path_nome_dir)

#%%
