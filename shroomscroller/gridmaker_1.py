def gridmaker(file):			#creates the grid
	row_a = "+-----"
	col_a = "|" 
	r = int(file[0][0]) #rows
	c = int(file[0][1]) #columns
	new_seq = file[1:]
	list_of_pairs = tuple(new_seq[i][j]+new_seq[i+r][j] for i in range(r) for j in range(c)) #i grouped the elements that should be in the same cell
	new_list_of_pairs = tuple(ch.replace(".", "") for ch in list_of_pairs) #removing the . as it should be read as empty input
	a = row_a*int(file[0][1]) +"+" 

	BBB = tuple(col_a+inside(x)+" " for x in new_list_of_pairs) #placing the cell-content tokens inside the cells
	BB = tuple(''.join(BBB[c*k:c*k+c]) for k in range(r)) #connecting the cells row-wise
	B = tuple(w+'|' for w in BB)
	

	return f"{''.join(a+'\n'+b+'\n' for b in B)}"+a #assembling the whole grid

def inside(seq): 
	if len(seq) == 3:
		return str(seq[1])+str(seq[2])+":"+str(seq[0])
	if len(seq) == 2:
		return " "+str(seq[1])+":"+str(seq[0])
	elif len(seq) == 1:
		return "  "+str(seq[0])+" "
	else:
		return "   "

	
