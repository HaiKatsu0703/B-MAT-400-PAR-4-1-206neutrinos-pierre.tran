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

clean:
	rm $(NAME)

fclean: clean

re: fclean all