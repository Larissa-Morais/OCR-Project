
# 🔠 OCR Project

Projeto de pré-processamento e extração de texto de imagens utilizando técnicas de Visão Computacional e OCR (Reconhecimento Óptico de Caracteres).

## 👩🏽‍💻Tecnologias Utilizadas
- Python 3.10+
- OpenCV
- NumPy
- Matplotlib
- Pytesseract

## 🧩Estrutura do Projeto

```
ocr-project/
|-- data/
|   nota.jpg
|
│-- outputs/
|   outputs.txt
|
|-- src/
|   preprocess.py 
|
|-- main
|
|-- readme.md
|
|__ requirements.txt

```

## 🛠️Instalação

1. **Clone o repositório:**
	```bash
	git clone <url-do-repositorio>
	cd ocr-project
	```
2. **Crie um ambiente virtual**
	```bash
	python -m venv .venv
	.venv\Scripts\activate
	```
3. **Instale as dependências:**
	```bash
	pip install -r requirements.txt
	```

## 💡Como Usar

1. **Coloque a imagem que deseja processar na pasta `data/` (exemplo: `nota.jpg`).**
2. **Execute o script principal:**
	```bash
	python main.py
	```
3. **Os resultados intermediários e finais serem visto no terminal.**

## 🦉Principais Etapas do Pipeline

1. **Leitura da imagem**: Carrega a imagem original.
2. **Conversão para tons de cinza**: Facilita o processamento e reduz ruídos de cor.
3. **Desfoque Gaussiano**: Suaviza a imagem para remover ruídos.
4. **Binarização adaptativa**: Destaca o texto em relação ao fundo.
5. **Operações morfológicas**: Remove ruídos e realça regiões de interesse.
7. **Preparação para OCR**: A imagem final pode ser usada em ferramentas como Tesseract.

## 👩🏽‍💻Autoria

**Desenvolvido por Larissa Morais** 


