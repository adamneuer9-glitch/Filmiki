#!/usr/bin/env python3
"""Real-ESRGAN realesr-general-x4v3 (SRVGGNetCompact) bez torcha: wczytuje .pth jako numpy, buduje graf ONNX, liczy onnxruntime.
Użycie: esr_onnx.py wagi.pth wej_dir wyj_dir  (klatki PNG)"""
import sys, zipfile, pickle, numpy as np, os, glob
import onnx
from onnx import helper, numpy_helper, TensorProto
def load_pth(path):
    z = zipfile.ZipFile(path); names = z.namelist(); root = names[0].split('/')[0]
    class U(pickle.Unpickler):
        def find_class(self, mod, name):
            if name == '_rebuild_tensor_v2':
                def r(storage, off, size, stride, *a):
                    arr = storage
                    return np.lib.stride_tricks.as_strided(arr[off:], shape=size, strides=[s*arr.itemsize for s in stride]).copy() if size else arr[off:off+1].copy()
                return r
            if name == 'OrderedDict':
                import collections; return collections.OrderedDict
            if mod.startswith('torch') and name.endswith('Storage'):
                return name
            return super().find_class(mod, name)
        def persistent_load(self, pid):
            _, stype, key, loc, n = pid
            dt = {'FloatStorage': np.float32, 'HalfStorage': np.float16}[stype if isinstance(stype,str) else stype]
            return np.frombuffer(z.read(f'{root}/data/{key}'), dtype=dt)
    d = U(z.open(f'{root}/data.pkl')).load()
    return d.get('params', d)
def build(sd):
    nodes, inits = [], []
    def W(name, arr): inits.append(numpy_helper.from_array(arr.astype(np.float32), name)); return name
    x = 'input'; i = 0; k = 0
    keys = sorted({int(n.split('.')[1]) for n in sd if n.startswith('body.')})
    for idx in keys:
        w = f'body.{idx}.weight'
        if w in sd and sd[w].ndim == 4:
            out = f't{k}'; k += 1
            nodes.append(helper.make_node('Conv', [x, W(w, sd[w]), W(f'body.{idx}.bias', sd[f'body.{idx}.bias'])], [out], pads=[1,1,1,1]))
            x = out
        elif w in sd:  # PReLU
            out = f't{k}'; k += 1
            nodes.append(helper.make_node('PRelu', [x, W(w, sd[w].reshape(-1,1,1))], [out])); x = out
    nodes.append(helper.make_node('DepthToSpace', [x], ['sr'], blocksize=4, mode='CRD'))
    nodes.append(helper.make_node('Resize', ['input', '', W('scales', np.array([1,1,4,4],np.float32))], ['up'], mode='nearest'))
    nodes.append(helper.make_node('Add', ['sr', 'up'], ['output']))
    g = helper.make_graph(nodes, 'esr', [helper.make_tensor_value_info('input', TensorProto.FLOAT, [1,3,None,None])],
                          [helper.make_tensor_value_info('output', TensorProto.FLOAT, [1,3,None,None])], inits)
    m = helper.make_model(g, opset_imports=[helper.make_opsetid('', 17)]); m.ir_version = 8
    return m.SerializeToString()
if __name__ == '__main__':
    import onnxruntime as ort
    from PIL import Image
    sd = load_pth(sys.argv[1]); so = ort.SessionOptions(); so.intra_op_num_threads = os.cpu_count()
    s = ort.InferenceSession(build(sd), so, providers=['CPUExecutionProvider'])
    os.makedirs(sys.argv[3], exist_ok=True)
    for f in sorted(glob.glob(sys.argv[2] + '/*.png')):
        o = sys.argv[3] + '/' + os.path.basename(f)
        if os.path.exists(o): continue
        a = np.asarray(Image.open(f).convert('RGB'), np.float32).transpose(2,0,1)[None] / 255
        y = s.run(None, {'input': a})[0][0].clip(0,1).transpose(1,2,0)
        Image.fromarray((y*255+0.5).astype(np.uint8)).save(o)
        print(o, flush=True)
