total_files = 25
processed_files = 18

unprocessed_files = total_files - processed_files

percent = (processed_files/total_files)*100

port_no = "8080"

port_text = int(port_no)

print("unprocessed files:",unprocessed_files)
print("percentage:",percent)
print("port no:",port_text)
