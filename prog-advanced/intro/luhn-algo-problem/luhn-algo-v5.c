#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

int is_valid(char *chk_cardNo);

int main(void){
	
	// Valid credit card numbers
	assert(is_valid("17893729974") == 1);
	assert(is_valid("371449635398431") == 1);
	assert(is_valid("376680816376961") == 1);
	assert(is_valid("6304000000000000") == 1);
	assert(is_valid("5063516945005047") == 1);
	
	// Invalid credit card numbers
	assert(is_valid("17893729975") == 0);
	assert(is_valid("371449635398432") == 0);
	assert(is_valid("376680816376962") == 0);
	assert(is_valid("6304000000000001") == 0);
	assert(is_valid("5063516945005048") == 0);

	return 0;
}

int is_valid(char *chk_cardNo)
{
	int chksum, n, len, i, tmp;

	len = strlen(chk_cardNo);
	i = len - 1;

	printf("card no: %s\n", chk_cardNo);

	chksum = chk_cardNo[len-1] ^ 0x30;
	
	if( (len-2)%2 == 0){
		while(i--){
			tmp = chk_cardNo[i] ^ 0x30; 
			n = tmp * (2 - i % 2);
			chksum = chksum + n/10 + n%10;
		}
	}else{
		while(i--){
			tmp = chk_cardNo[i] ^ 0x30;
			n = tmp * (1 + i % 2);
			chksum = chksum + n/10 + n%10;
		}
	}
	
	return chksum%10 == 0;
}
