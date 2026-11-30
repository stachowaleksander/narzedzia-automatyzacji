.PHONY: all clean

all:
	latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

clean:
	latexmk -C && rm -f *.aux *.log *.out *.toc *.fdb_latexmk *.fls *.synctex.gz
