def metrics(tp,tn,fp,fn):
    total=tp+tn+fp+fn
    accuracy=(tp+tn)/total if total else 0
    precision=tp/(tp+fp) if tp+fp else 0
    recall=tp/(tp+fn) if tp+fn else 0
    f1=2*precision*recall/(precision+recall) if precision+recall else 0
    print("Confusion Matrix")
    print(f"                 Predicted +   Predicted -")
    print(f"Actual +             {tp:5d}          {fn:5d}")
    print(f"Actual -             {fp:5d}          {tn:5d}")
    print(f"Accuracy : {accuracy:.4f} ({accuracy*100:.2f}%)")
    print(f"Precision: {precision:.4f}")
    print(f"Recall   : {recall:.4f}")
    print(f"F1-Score : {f1:.4f}")

if __name__=="__main__":
    metrics(tp=42,tn=50,fp=8,fn=5)
