og_string = "UNAUTHORIZED   ACCESS   DETECTED"
clean_string = og_string.strip()
lower_strig = clean_string.lower()
new_string = lower_strig.replace("unauthorized","suspicious")

print("original string:",og_string)
print("clean string:",clean_string)
print("lower string:",lower_strig)
print("replaced string:",new_string)