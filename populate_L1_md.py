import pandas as pd
import os
'''
Populate all md files with Level1 names.
For ex: pole-hardware/pole-hardware.md

Ignores those assets which do not have any sub assets in level2 
basically ignore if level 2 has 'Attributes'
'''
basepath = './'
#print(os.listdir(basepath))

#Get only folder names and ignore other files in basepath
dirs=[name for name in os.listdir(basepath) if os.path.isdir(os.path.join(basepath, name))]
print(dirs)

for fldr in dirs:
    if fldr=='.git':
        continue
    with open(fldr+'/'+fldr+'.md','a') as f:
        f.write('\n\n## Sub-categories\n')

        #Continue if the markdown is for Level1 file AND if it is a _Sidebar file
        mdfiles=[mdf for mdf in os.listdir(fldr) if not mdf[:-3] == fldr and not mdf[0]=="_"  ]
        print(fldr,mdfiles,'\n')
        
        for asset in mdfiles:

            #Write the page links for every asset category
            # i.e * [Cable Brace](Cable-Brace)
            f.write("* [{}]({})\n".format(asset[:-3].replace('-',' '), asset[:-3]))
        