#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

int is_valid(char *chk_cardNo);

int main(void){
	assert(is_valid("17893729974") == 1);
	assert(is_valid("371449635398431") == 1);
	assert(is_valid("376680816376961") == 1);
	assert(is_valid("6304000000000000") == 1);
	assert(is_valid("5063516945005047") == 1);
	
	assert(is_valid("17893729975") == 0);
	assert(is_valid("371449635398432") == 0);
	assert(is_valid("376680816376962") == 0);
	assert(is_valid("6304000000000001") == 0);
	assert(is_valid("5063516945005048") == 0);
	
	printf("done\n");

	return 0;
}

int is_valid(char *chk_cardNo)
{
	int len = strlen(chk_cardNo);
	char tempStr[2];
	int product, sum, mod, chksum;

	strncpy(tempStr,&chk_cardNo[len-1],2);
	tempStr[1] = '\0';
	chksum = atoi(&tempStr[0]);

	if( (len-2)%2 == 0){
		for(int i = len-2; i >= 0; i--){
			if( i%2 == 0 ){
				strncpy(tempStr,&chk_cardNo[i],2);
				tempStr[1] = '\0';
				product = atoi(&tempStr[0]) * 2;
				if( product >= 10 ){
					mod = product%10;
					sum = 1+mod;
					chksum = chksum + sum;
				}else{
					chksum = chksum + product;
				}
			}else{
				strncpy(tempStr,&chk_cardNo[i],2);
				tempStr[1] = '\0';
				chksum = chksum + atoi(&tempStr[0]);
			}
		}
	}else{
		for(int i = len-2; i >= 0; i--){
			if( i%2 == 1 ){
				strncpy(tempStr,&chk_cardNo[i],2);
				tempStr[1] = '\0';
				product = atoi(&tempStr[0]) * 2;
				if( product >= 10 ){
					mod = product%10;
					sum = 1+mod;
					chksum = chksum + sum;
				}else{
					chksum = chksum + product;
				}
			}else{
				strncpy(tempStr,&chk_cardNo[i],2);
				tempStr[1] = '\0';
				chksum = chksum + atoi(&tempStr[0]);
			}
		}
	}

	if( chksum%10 != 0 ){
		return 0;
	}else{
		return 1;
	}
}
