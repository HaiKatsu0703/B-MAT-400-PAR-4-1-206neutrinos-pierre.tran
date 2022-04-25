##
## EPITECH PROJECT, 2022
## Epitech [WSL: Ubuntu-18.04]
## File description:
## Makefile
##

SRC	=	src/206neutrinos.py

OBJ	=	$(SRC)

NAME =	206neutrinos

all:
	cp --o $(OBJ) $(NAME)

exe:
	cp --o $(OBJ) $(NAME)
	clear
	./206neutrinos 12000 297514 297912 4363

clean:
	rm $(NAME)

fclean: clean

re: fclean all