from text import text

tokens = text.encode("utf-8")
#encode text to bytes

tokens = list(map(int, tokens))
#convert bytes to list of integers

#loop through the list of tokens and count the frequency 
# of each pair of consecutive tokens
def get_stats(ids):
    counts = {}
    for pair in zip(ids, ids[1:]): # Pythonic way to iterate consecutive elements
        counts[pair] = counts.get(pair, 0) + 1
    return counts

stats = get_stats(tokens)


#find the most frequent pair of consecutive tokens
top_pair = max(stats, key=stats.get)

#replace all consecutive occurences of pair with the new token idx
def merge(ids, pair, idx):
  newids = []
  i = 0
  while i < len(ids):
    # if we are not at the very last position AND the pair matches, replace it
    if i < len(ids) - 1 and ids[i] == pair[0] and ids[i+1] == pair[1]:
      newids.append(idx)
      i += 2
    else:
      newids.append(ids[i])
      i += 1
  return newids


vocab_size = 276     # the desired final vocabulary size
num_merges = vocab_size - 256  # number of merges to perform
ids = list(tokens) # copy so we don't destroy the original list

merges = {} # (int, int) -> int

# perform the merges to build the vocabulary
for i in range(num_merges):
  stats = get_stats(ids)
  pair = max(stats, key=stats.get)
  idx = 256 + i
  ids = merge(ids, pair, idx)
  merges[pair] = idx 



#merge={"AB":256,"CD":257,...}

vocab = {idx: bytes([idx]) for idx in range(256)}

# build the vocabulary
for (p0, p1), idx in merges.items():
    vocab[idx] = vocab[p0] + vocab[p1]


#decoding a list of integers (tokens) to string
def decode(ids):
  # given ids (list of integers), return Python string
  tokens = b"".join(vocab[idx] for idx in ids)
  text = tokens.decode("utf-8", errors="replace")
  return text


#encoding a string to list of integers (tokens)
def encode(text):
  # given a string, return list of integers (the tokens)
  tokens = list(text.encode("utf-8"))

  while len(tokens) >= 2:
    stats = get_stats(tokens)
    
    #frequency of each pair of consecutive tokens

    for pair in stats.keys():

      #loop through all pairs in stats and replace 
      # the pair with the new token idx only if the pair 
      # is in the merge dictionary,else continue to the next pair
   
      if pair in merges:
        idx = merges[pair]
        tokens = merge(tokens, pair, idx)
      else:
        continue 
    break
    
  return tokens

print('final tokens',encode("hello world")) 



