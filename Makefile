.PHONY: all guide report clean

LATEXMK = latexmk -pdf -interaction=nonstopmode -halt-on-error

all: guide report

guide:
	cd przewodnik && $(LATEXMK) przewodnik.tex

report:
	cd szablon_sprawozdania && $(LATEXMK) main.tex

clean:
	cd przewodnik && latexmk -C && rm -f *.aux *.log *.out *.toc *.fdb_latexmk *.fls *.synctex.gz
	cd szablon_sprawozdania && latexmk -C && rm -f *.aux *.log *.out *.toc *.fdb_latexmk *.fls *.synctex.gz
