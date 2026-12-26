"""python3 clean.py: paints the real company names out of the warehouse photo (writes assets_ph/st/<name>_c.jpg, which stage.py uses)"""
import os, cv2, numpy as np
F = os.path.dirname(os.path.abspath(__file__))+'/assets_ph/st/industrial_pipe_and_valve_02'
def run():
    i = cv2.imread(F+'.jpg'); m = np.zeros(i.shape[:2], 'u1')
    for x0, y0, x1, y1, bright in ((1817, 2181, 1894, 2205, 1), (1944, 2165, 1968, 2187, 1), (1361, 2134, 1390, 2153, 0), (1439, 2108, 1464, 2127, 0), (2285, 2125, 2351, 2146, 0)):
        c = i[y0:y1, x0:x1].astype('f4').mean(2); r = np.median(c); d = (c-r) if bright else (r-c)
        m[y0:y1, x0:x1] = cv2.dilate((d > 7).astype('u1'), np.ones((3, 3), 'u1'))*255
    o = cv2.inpaint(i, m, 5, cv2.INPAINT_TELEA); cv2.imwrite(F+'_c.jpg', o, [1, 97]); return i, o
if __name__ == '__main__': run()
