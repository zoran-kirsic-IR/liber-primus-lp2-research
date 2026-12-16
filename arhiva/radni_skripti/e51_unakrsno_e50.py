# Unakrsna provjera: najbolji kandidat E50(6) (cAuUz.jpg, str. 27) pod E51 skenom; 200 nula iste duljine po preslikavanju.
import sys
src = open('/home/user/cicada_lp2/cicada_istrazivanje.py', encoding='utf-8').read().split('if __name__')[0]
mod = type(sys)('cic'); mod.__dict__['__name__'] = 'cic'; sys.modules['cic'] = mod
exec(compile(src, 'cic', 'exec'), mod.__dict__)
if __name__ == '__main__':
    import numpy as np
    mod.EXT = '/home/user/cicada_lp2/podaci/ext'; mod._E51.update(img=None); S = mod._e51_sources()
    C, N, BND, LP, glob_f, local_f = mod._e50_tools(); LM = mod._e51_lm(4); p = 27
    nm = [k for k in S if k.endswith('cAuUz.jpg')][0]; print(nm)
    with mod._e51_pool(None) as pool:
        for mp in ('mod', 'rej', 'b5'):
            k = mod._e48_map(S[nm], mp)
            nul = np.array([r[0] for _, r in pool.imap(mod._e51_job, [('nul', len(k), 700000 + i, -1, [p]) for i in range(200)], chunksize=4)])
            for sg in (-1, 1):
                obs, _ = mod._e51_scan(C[BND[p]:BND[p + 1]], k, sg, LM)
                print(f'  {mp} {sg:+d} L={len(k)}: opaženo {obs:.1f}, nula {nul.mean():.1f} ± {nul.std():.1f} (max {nul.max():.1f}) → z {(obs - nul.mean()) / nul.std():+.2f}, Gumbel p {mod._e51_gumbel(nul, obs):.3g}')
