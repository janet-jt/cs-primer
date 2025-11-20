#include <stdio.h>
#include <string.h>

#define GRIDLEN 9

int countRound(int c);
int checkInput(char *grid, int input);
int checkResult(int *grid);

void printGrid(char *grid);
void draw(char player, char *grid, int input);
void drawNum(int playerNo, int *gridNum, int input);

int main(void){
	char inputStr[2];
	char player[2] = {'x', 'o'};
	char grid[GRIDLEN] = {'1', '2', '3','4', '5', '6','7', '8', '9'};
	
	int playerNo, count, input, chk;
	int gridNum[GRIDLEN] = {2, 3, 4, 5, 6, 7, 8, 9, 10};

	printf("Welcome to tic-tac-toe game\n");
	printf("Game Start....\n\n");
	count = 0;
	printGrid(grid);
	while(countRound(count)){
		playerNo = count % 2;
		printf("Your turn - Player %c [Select 1-9] : ", player[playerNo]);
		scanf(" %s", inputStr);
		if(strlen(inputStr) == 1){
			input = (inputStr[0] ^ 0x30) - 1;
			if(checkInput(grid, input) == 1){
				draw(player[playerNo], grid, input);
				drawNum(playerNo, gridNum, input);
				printGrid(grid);
				if(count >= 4){
					chk = checkResult(gridNum);
					if(chk){
						printf("Player %c - You Win!\n", player[playerNo]);
						break;
					}
					if(chk != 1 && count == 8){
						printf("Draw!\n");
						break;
					}
				}
				count++;
			}
		}else{
			printf("Please enter [1-9]!\n");
		}
	}
	return 0;
}

int checkInput(char *grid, int input){
	if( input < 0 || input > 8){
		printf("Please enter [1-9]!\n");
		return 0;
	}

	if( grid[input] == 'x' || grid[input] == 'o'){
		printf("Marked!");
		return 0;
	}else{
		return 1;
	}

}

int countRound(int c){
	if(c < GRIDLEN)
		printf("\n...Round %d\n", c+1);
	return c < GRIDLEN;
}

int checkResult(int *grid){
	if(	(grid[0] == grid[1] && grid[1] == grid[2]) ||
		(grid[3] == grid[4] && grid[4] == grid[5]) ||
		(grid[6] == grid[7] && grid[7] == grid[8]) ||
		(grid[0] == grid[3] && grid[3] == grid[6]) ||
		(grid[1] == grid[4] && grid[4] == grid[7]) ||
		(grid[2] == grid[5] && grid[5] == grid[8]) ||
		(grid[0] == grid[4] && grid[4] == grid[8]) ||
		(grid[2] == grid[4] && grid[4] == grid[6])){
		return 1;
	}else{
		return 0;
	}
}

void printGrid(char *grid){
	for(int i=0; i<GRIDLEN; i++){
		printf(" %c ", grid[i]);
		if( i != GRIDLEN-1 ){
			if( i == 2 || i == 5){
				printf("\n--- ---- ----\n");
			}else{
				printf("| ");
			}
		}
	}
	printf("\n\n");
}

void draw(char player, char *grid, int input){
	grid[input] = player;
}

void drawNum(int playerNo, int *gridNum, int input){
	gridNum[input] = playerNo;
}
