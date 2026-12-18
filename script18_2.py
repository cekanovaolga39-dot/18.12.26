print(__name__)

def greet_user(user_name):
	print(f'Привет, {user_name}!')

if __name__ == '__main__':
	name = 'Паша'
	greet_user(name)