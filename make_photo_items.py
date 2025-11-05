import sys


def main(start: int, end: int):
    with open('photo_{}-{}.txt'.format(start, end), 'w') as f:
        f.write('\n'.join(['photo:'+str(i) for i in range(start, end+1)])+'\n')

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))

