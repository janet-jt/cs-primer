#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

static const int lookup[10] = {0, 2, 4, 6, 8, 1, 3, 5, 7, 9};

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
	int chksum, len, i, tmp;

	i = len = strlen(chk_cardNo) - 1;
	chksum = chk_cardNo[len] ^ 0x30;

	while(i--){
		tmp = chk_cardNo[i] ^ 0x30; 
		chksum += (len - i)%2 == 1 ? lookup[tmp] : tmp;
	}
	
	return chksum%10 == 0;
}
