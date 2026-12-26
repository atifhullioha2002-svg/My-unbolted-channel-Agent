import onnxruntime as ort, numpy as np, cv2, time, sys
so = ort.SessionOptions(); so.intra_op_num_threads = 2
import os
S = ort.InferenceSession(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rife49.onnx'), so, providers=['CPUExecutionProvider'])
def interp(a, b, t=.5):
    h, w = a.shape[:2]; ph, pw = (32 - h % 32) % 32, (32 - w % 32) % 32
    def prep(x):
        x = cv2.copyMakeBorder(x, 0, ph, 0, pw, cv2.BORDER_REPLICATE)
        return np.ascontiguousarray(x[..., ::-1].transpose(2, 0, 1)[None].astype(np.float32) / 255.)
    o = S.run(None, {'img0': prep(a), 'img1': prep(b), 'timestep': np.array([t], np.float32)})[0][0]
    o = (o.transpose(1, 2, 0)[..., ::-1] * 255).clip(0, 255).astype(np.uint8)
    return o[:h, :w]
if __name__ == '__main__':
    a = cv2.imread(sys.argv[1]); b = cv2.imread(sys.argv[2]); t0 = time.time(); o = interp(a, b); print('time', time.time() - t0)
    cv2.imwrite(sys.argv[3], o)
