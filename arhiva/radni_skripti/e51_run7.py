# Ponovljeni korak (7) E51 --full nakon ispravka indeksa stranice (isti kod kao u cmd_e51 --full: _e51_grid + _e51_own).
import sys, time
src = open('/home/user/cicada_lp2/cicada_istrazivanje.py', encoding='utf-8').read().split('if __name__')[0]
mod = type(sys)('cic'); mod.__dict__['__name__'] = 'cic'; sys.modules['cic'] = mod
exec(compile(src, 'cic', 'exec'), mod.__dict__)
if __name__ == '__main__':
    mod.EXT = '/home/user/cicada_lp2/podaci/ext'
    C, N, BND, LP, glob_f, local_f = mod._e50_tools(); LM = mod._e51_lm(4)
    mod._E51.update(img=None); S = mod._e51_sources(); t0 = time.time()
    with mod._e51_pool(None) as pool:
        zf = mod._e51_grid(pool, t0); mod._e51_own(pool, C, BND, LM, S, zf, t0)
