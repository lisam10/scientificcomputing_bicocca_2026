import random
import argparse
from numba import njit

@njit
def markov_chain(ndays=int(1e6), day0=0):
    day0_prob = [0.9, 0.075, 0.025]
    day1_prob = [0.15, 0.8, 0.05]
    day2_prob = [0.25, 0.25, 0.5]
    
    def choice(prob):
        r = random.randrange(0, 1000, step=1)
        r = r/1000.
        if 0.0 <= r < prob[0]: nextday=0
        elif prob[0] <= r < (prob[0] + prob[1]): nextday=1
        else: nextday=2
        return nextday
        
    chain = [day0]
    for i in range(1, ndays):
        if chain[i-1] == 0: chain.append( choice(day0_prob) )
        elif chain[i-1] == 1: chain.append( choice(day1_prob) )
        else: chain.append( choice(day2_prob) )

    return chain

@njit
def cumulative_fraction(chain, day):
    cumulative_fraction = []
    n = 0
    for i,c in enumerate(chain):
        if c == day: n+=1
        cumulative_fraction.append( n/(i+1) )

    return cumulative_fraction

def setup_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("-n", help="-n takes the total number of days", type=int, default=int(1e6))
    parser.add_argument("-d", help="-d takes the starting day", type=int, default=0)

    return parser.parse_args()

def whichday(day):
    if day == 0: return 'Bull market'
    elif day == 1: return 'Bear market'
    elif day == 2: return 'Stagnant market'

if __name__ == "__main__":
    args = setup_args()

    if args.n:
        print(f'Number of days set to {args.n}.')
    if args.d:
        print(f'{whichday(args.d)} on day 0.')

    print('Running the chain -----------------')
    chain = markov_chain(args.n, args.d)
    print(f'Final cumulative fraction:\nBull market\t{cumulative_fraction(chain, 0)[-1]}\nBear market\t{cumulative_fraction(chain, 1)[-1]}\nStagnant market\t{cumulative_fraction(chain, 2)[-1]}')