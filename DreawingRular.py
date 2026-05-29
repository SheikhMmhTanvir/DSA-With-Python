def drewLine(tickLength, trickLable=' '):
    line= "_"*tickLength
    if trickLable:
        line+=' '+trickLable
    print(line)

def drawInterval(centerLength):
    if centerLength>0:
        drawInterval(centerLength-1)
        drewLine(centerLength)
        drawInterval(centerLength-1)

def drawRuler(inch, majorLength):
    drewLine(majorLength,'0')
    for j in range(1, 1+inch):
        drawInterval(majorLength-1)
        drewLine(majorLength, str(j))
drawRuler(2, 4)