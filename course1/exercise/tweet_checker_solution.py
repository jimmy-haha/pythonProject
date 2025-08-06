tweet = input('please input your tweet: \n')
print('*' * 30)

max_chars = 140
if len(tweet) > max_chars:
    print(f'your {len(tweet)} is {len(tweet) - max_chars} chars too long')
else:
    print('your tweet is just fine')