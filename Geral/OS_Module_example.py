import os


# ## Principais 

# ### Dados do sistema:

sistema = os.environ
print(sistema)

print(sistema["USERNAME"])


# ## Trabalhando com pastas:


# ### os.getcwd():

caminho = os.getcwd()
print(caminho)


# ### os.chdir():

novo_caminho = r"C:\Users\FelippeM\PyA"
os.chdir(novo_caminho) 
print(os.getcwd())


# ### os.mkdir()  e os.listdir()

os.mkdir("TESTE") # Cria uma pasta
print(os.listdir()) # Lista todos os arquivos de uma pasta


# ### os.mkdirs()

caminho = r"C:\Users\User\PyA\TESTE\PrimeiraPasta\SegundaPasta\TerceiraPasta"
os.makedirs(caminho)


# ### os.rmdir()

#só quando a pasta estiver vazia
os.rmdir(r'C:\Users\User\PyA\TESTE\PrimeiraPasta\SegundaPasta\TerceiraPasta')


pastas = os.scandir(r"C:\Users\FelippeM\PyA")
for _dir in pastas:
    print (_dir.is_file())
    #print (_dir.is_dir())
    #print (_dir.path)
    

# ## Trabalhando com arquivos:

# ### os.startfile()

os.getcwd()
os.startfile('arquivo.txt')


# ### os.rename()

os.rename('arquivo.txt','novoarquivo.txt')


# ### os.remove()

os.remove('novoarquivo.txt')


# ### os.walk()

for root, dirs, files in os.walk(os.getcwd()):
        print(root)


# ### Mover arquivos sem copiar

lista_arquivos = os.listdir(caminho)

for arquivo in lista_arquivos:
    
    # Verificando se o arquivo possui uma extensão especifica
    if '.extensao' in arquivo:
        
        # Verificando se no nome do arquivo possui um texto especifico, adiciona na pasta correspondente ao texto
        if 'NewFolder1' in arquivo:
            os.rename(f'Folder/{arquivo}', f'Folder/NewFolder1/{arquivo}')
        if 'NewFolder2' in arquivo:
            os.rename(f'Folder/{arquivo}', f'Folder/NewFolder2/{arquivo}')
        if 'NewFolder3' in arquivo:
            os.rename(f'Folder/{arquivo}', f'Folder/NewFolder3/{arquivo}')



# ## Caminhos ( submódulo os.path)
# https://python.readthedocs.io/en/stable/library/os.path.html#module-os.path


# ### os.path.basename()

print(os.getcwd())
print(os.path.basename(os.getcwd()))


# ### os.path.commonpath()

caminho1=r'C:\Users\User\OneDrive\AreadeTrabalho\Pasta_raiz\PastaRaiz1\Pasta1'
caminho2=r'C:\Users\User\OneDrive\AreadeTrabalho\Pasta_raiz\PastaRaiz1\Pasta2\OutraPasta'
print(os.path.commonpath([caminho1,caminho2]))


# ### os.path.commonprefix()

print(os.path.commonprefix([caminho1, caminho2]))


# ### os.path.dirname()

print(os.path.dirname(caminho2))


# ### os.path.getmtime()

print(os.path.getmtime(caminho2))


# ### os.path.join()

drive = "C:"
usuario = "User"
pasta_base = "TESTE"

caminho = os.path.join(drive,r'\Users',usuario,'PyA',pasta_base)
print(caminho)

os.chdir(caminho)

