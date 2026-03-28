import os
def listOfPaths(originPath):
    pathList=[]
    
    newPaths=os.listdir(originPath)
    for path in newPaths:
        if os.path.isdir(os.path.join(originPath,path)):
            pathList.extend(listOfPaths(os.path.join(originPath,path)))
        else:
            pathList.append(os.path.join(originPath,path))
    return pathList




