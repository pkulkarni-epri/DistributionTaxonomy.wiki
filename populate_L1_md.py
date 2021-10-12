import pandas as pd
import os

basepath = './'
#print(os.listdir(basepath))

#Get only folder names and ignore other files in basepath
dirs=[name for name in os.listdir(basepath) if os.path.isdir(os.path.join(basepath, name))]
print(dirs)

for fldr in dirs:
    if fldr=='.git':
        continue
    if os.path.exists(fldr+'/'+fldr+'.md'):
        continue
    with open(fldr+'/'+fldr+'.md','w') as f:
        # f.write('## Sub-categories\n')

        #Continue if the markdown is for Level1 file AND if it is a _Sidebar file
        mdfiles=[mdf for mdf in os.listdir(fldr) if not mdf[:-3] == fldr and not mdf[0]=="_"  ]
        print(fldr,mdfiles,'\n')
        
        for asset in mdfiles:
            pass
            #Write the page links for every asset category
            # i.e * [Cable Brace](Cable-Brace)
            # f.write("* [{}]({})\n".format(asset[:-3].replace('-',' '), asset[:-3]))
        