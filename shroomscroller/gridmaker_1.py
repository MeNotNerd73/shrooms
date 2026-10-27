def gridmaker(file):
	row_a = "+-----"
	col_a = "| " 
	r = int(file[0][0]) #rows
	c = int(file[0][1]) #columns
	new_seq = file[1:]
	list_of_pairs = tuple(new_seq[i][j]+new_seq[i+r][j] for i in range(r) for j in range(c)) #i grouped the elements that should be in the same cell
	new_list_of_pairs = tuple(ch.replace(".", "") for ch in list_of_pairs) #removing the . as it should be read as empty input
	a = row_a*int(file[0][1]) +"+"

	BBB = tuple(col_a+inside(x)+" " for x in new_list_of_pairs)
	BB = tuple(''.join(BBB[c*k:c*k+c]) for k in range(r))
	B = tuple(w+'|' for w in BB)
	

	return f"{''.join(a+'\n'+b+'\n' for b in B)}"+a

def inside(seq):
	if len(seq) == 2:
		return str(seq[1])+":"+str(seq[0])
	elif len(seq) == 1:
		return " "+str(seq[0])+" "
	else:
		return "   "
#r = int(seq[0][0]) #rows
#c = int(seq[0][1]) #columns
#new_seq = seq[1:] #the data after the 1st line in map file
#m = tuple((new_seq[i][j],new_seq[i+r][j]) for i in range(r) for f in range(c))

#print(gridmaker(data))
#print(list_of_pairs)
#print(row_a)

#f"{a}\n{b}\n"*int(file[0][1])+f"{a}"