import datetime
from datetime import datetime
import numpy as np

def get_label(tipo):
 labels={'Class_1':1,'Class_2':2,'Class_3':3,'Class_4':4,'Class_5':5,'Class_6':6,'Class_7':7,'Class_8':8,'Class_9':9}
 label=labels[tipo]
 return label

def make_columns():
    col_train=['id','target']
    col_test=['id']
    for k in range(1,94):
        col_train.append(str(k))
        col_test.append(str(k))
    return col_train, col_test

# j is the 0-based feature index (93 features, names '1'..'93', values line[1..93]).
# shift=1: train layout (name=col[j+2]); shift=0: test layout (name=col[j+1]).
# Train guards the whole loop on line[1]; test guards each element on line[j+1].
def build_categoricals(col, line, shift):
    cat = ""
    for j in range(93):
        guard = line[1] if shift else line[j + 1]
        if guard != "":
            cat += "|feat_%s %s" % (col[j + 1 + shift], line[j + 1])
    return cat

def csv_to_vw(loc_csv, loc_output, train=True):
    start = datetime.now()
    col_train, col_test = make_columns()
    col = col_train if train else col_test
    shift = 1 if train else 0

    print("\nTurning %s into %s. Is_train_set? %s"%(loc_csv,loc_output,train))
    i = open(loc_csv, "r")
    j = open(loc_output, 'wb')
    counter=0
    with i as infile:
        line_count=0
        for line in infile:
            # to counter the header
            if line_count==0:
                line_count=1
                continue
            counter = counter+1
            line = line.split(",")
            categorical_features = build_categoricals(col, line, shift)
            if train:
                categorical_features += '\n'
            if train: #we care about labels
                label=get_label(line[94].rstrip('\n'))
                j.write( "%s '%s %s" % (label,line[0],categorical_features))
            else: #we dont care about labels
                j.write("1 '%s %s" % (line[0],categorical_features) )
            # Reporting progress every 1000 rows
            if counter % 1000== 0:
                print("%s\t%s"%(counter, str(datetime.now() - start)))

    print("\n %s Task execution time:\n\t%s"%(counter, str(datetime.now() - start)))

csv_to_vw("path_to_yourdata/train.csv", "./train.vw",train=True)
csv_to_vw("path_to_yourdata/test.csv", "./test.vw",train=False)
