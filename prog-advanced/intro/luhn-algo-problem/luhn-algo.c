#include <stdio.h>
#include <string.h>
#include <stdlib.h>

int main(int argc, char *argv[]){
	if ( argc != 2 ){
		fprintf(stderr, "Usage: %s [Credit card no]\n", argv[0]);
		return 1;
	}
	
	int len = strlen(argv[1]);
	
	char sub_cardNo[len+2];
	char chk_cardNo[len+2];
	char tempStr[2];
	int product, sum, mod, chksum;

	strncpy(chk_cardNo, argv[1], len+1);
	strncpy(sub_cardNo, argv[1], len+1);
	sub_cardNo[len-1] = '\0';

	chksum = atoi(&chk_cardNo[len-1]);

	for(int i = strlen(sub_cardNo); i > 0; i--){
		if( i%2 == 0){
			strncpy(tempStr,&sub_cardNo[i-1],2);
			tempStr[1] = '\0';
			product = atoi(&tempStr[0]) * 2;
			if( product > 10 ){
				mod = product%10;
				sum = 1+mod;
				chksum = chksum + sum;
			}else{
				chksum = chksum + product;
			}
		}else{
			strncpy(tempStr,&chk_cardNo[i-1],2);
			tempStr[1] = '\0';
			chksum = chksum + atoi(&tempStr[0]);
		}
	}

	if( chksum%10 != 0 ){
		printf("This credit card number is not valid!\n");
	}else{
		printf("This credit card number is valid!\n");
	}
	
	return 0;
}

