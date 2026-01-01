def file_creator(filename, x):
    """It Takes A File Name As And Another Argument x As Input And It Create Files Which Stores x In Separate Lines"""
    with open(filename, 'a') as f:
        f.write(str(x) + '\n')
    f.close()


def file_reader(filename):
    """It Takes A File Name As Input Which Contains Numbers In Separate Lines And It Returns There Average And Count"""
    with open(filename, 'r') as g:
        data = g.readlines()
        no_data = 0
        total_data = 0
        for i in data:
            total_data += float(i.strip())
            no_data += 1
    g.close()
    return f"Average Time Of FOR Loop For {no_data} Experiments: {total_data / no_data}"


def main():
    print("YET TO BE COMPLETE")


if __name__ == '__main__':
    main()
