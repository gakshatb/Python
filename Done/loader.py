import time
for i in range(5):
    print(f"\rLoading {i}/5", end='')
    time.sleep(0.5)
    print(f"\rLoading. {i}/5", end='')
    time.sleep(0.5)
    print(f"\rLoading.. {i}/5", end='')
    time.sleep(0.5)
    print(f"\rLoading... {i}/5", end='')
    time.sleep(0.5)
    if i == 4:
        print(f"\rLoading... 5/5")
print(f"Loading complete! {"\U0001F600"}")
