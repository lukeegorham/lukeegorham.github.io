import urllib.request

from Cython import char

url = "https://api.ipify.org"
public_ip = urllib.request.urlopen(url, timeout=5).read().decode("utf-8").strip()
link_to_homepage = "  <meta http-equiv=\"refresh\" content=\"1; url=https://" + public_ip+":8080\">\n"

print(f"Public IP: {public_ip}")

# Update files
with open("index.html", "r+") as f:
    file = []
    for each_line in f:   # copy contents into file array of lines
        file.append(each_line)
    for count in range(1, len(file)):   # update the url with the new public IP
        if "url" in file[count]:
            file[count] = link_to_homepage
            break
    
    f.seek(0)   # go back to the beginning of the file and write updated lines
    for lines in file:
        f.write(lines)
    f.close()
input("Successfully updated index.html with the new public IP. Press Enter to exit...")
