label_test = "SUBHRADIP MISHRA" 
encoded_label = label_test.encode("utf-8")
print(f"Non Encoded label: {label_test}")
print(f"Encoded label: {encoded_label}")
decoded_label = encoded_label.decode("utf-8")
print(f"Decoded label:{decoded_label}")