"""Detection test for the printed T00 module (0.6 mm nozzle): markers, ChArUco corners, robustness, geometry."""
import sys
import cv2
import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import charuco_kacheln as ck

TILE = 0
board = ck.make_board(TILE, ck.SQUARE, ck.MODUL)
DICT = ck.dictionary()
EXPECTED = set(range(TILE * 32, TILE * 32 + 32))


def params(strict=False, subpix=True):
    p = cv2.aruco.DetectorParameters()
    if subpix:
        p.cornerRefinementMethod = cv2.aruco.CORNER_REFINE_SUBPIX
    if strict:
        p.errorCorrectionRate = 0.0  # no bit error correction: shows whether bits are read cleanly
    return p


def detect(gray, strict=False):
    det = cv2.aruco.ArucoDetector(DICT, params(strict))
    mc, mi, rej = det.detectMarkers(gray)
    ids = set() if mi is None else set(int(i) for i in mi.ravel())
    cc, ci = None, None
    if mi is not None and len(mi) > 0:
        cc, ci, _, _ = cv2.aruco.CharucoDetector(board).detectBoard(gray, markerCorners=mc, markerIds=mi)
    return mc, mi, ids, rej, cc, ci


def geometry(cc, ci):
    """Homography fit board-mm -> image; residual in px and mm (includes lens distortion of the phone)."""
    if ci is None or len(ci) < 8:
        return None
    obj = board.getChessboardCorners()[ci.ravel()][:, :2].astype(np.float32)
    img = cc.reshape(-1, 2).astype(np.float32)
    H, _ = cv2.findHomography(obj, img, 0)
    proj = cv2.perspectiveTransform(obj.reshape(-1, 1, 2), H).reshape(-1, 2)
    res_px = np.linalg.norm(proj - img, axis=1)
    Hi = np.linalg.inv(H)
    back = cv2.perspectiveTransform(img.reshape(-1, 1, 2), Hi).reshape(-1, 2)
    res_mm = np.linalg.norm(back - obj, axis=1)
    px_per_mm = np.linalg.norm(proj[np.argmax(obj[:, 0])] - proj[np.argmin(obj[:, 0])]) / (obj[:, 0].max() - obj[:, 0].min())
    return dict(n=len(ci), rms_px=float(np.sqrt((res_px ** 2).mean())), max_px=float(res_px.max()),
                rms_mm=float(np.sqrt((res_mm ** 2).mean())), max_mm=float(res_mm.max()), px_per_mm=float(px_per_mm))


def report(name, gray):
    mc, mi, ids, rej, cc, ci = detect(gray)
    _, _, ids_s, _, _, _ = detect(gray, strict=True)
    g = geometry(cc, ci)
    wrong = ids - EXPECTED
    line = (f"{name:28s} {gray.shape[1]}x{gray.shape[0]}  markers {len(ids & EXPECTED):2d}/32"
            f"  ohne Fehlerkorrektur {len(ids_s & EXPECTED):2d}/32  falsche IDs {sorted(wrong)}  rejected {len(rej)}")
    if g:
        line += (f"  | Ecken {g['n']:2d}/49  RMS {g['rms_px']:.2f}px = {g['rms_mm']:.3f}mm"
                 f"  max {g['max_mm']:.3f}mm  ({g['px_per_mm']:.1f} px/mm)")
    else:
        line += "  | keine ChArUco-Ecken"
    print(line)
    return mc, mi, cc, ci


def main(paths, outdir):
    for path in paths:
        bgr = cv2.imread(path)
        gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
        print(f"\n== {path.split(chr(92))[-1]}")
        mc, mi, cc, ci = report("original", gray)
        # robustness: smaller images (camera further away / lower resolution)
        for s in (0.5, 0.35, 0.25, 0.18, 0.12):
            report(f"skaliert {s:.2f}", cv2.resize(gray, None, fx=s, fy=s, interpolation=cv2.INTER_AREA))
        # robustness: blur (motion / focus) and noise
        for k in (5, 9, 15):
            report(f"unscharf k={k}", cv2.GaussianBlur(gray, (k, k), 0))
        noisy = np.clip(gray.astype(np.int16) + np.random.default_rng(0).normal(0, 12, gray.shape), 0, 255).astype(np.uint8)
        report("Rauschen sigma 12", noisy)
        # low contrast (dim light)
        report("Kontrast 35 %", (gray.astype(np.float32) * 0.35 + 60).astype(np.uint8))
        vis = bgr.copy()
        if mi is not None:
            cv2.aruco.drawDetectedMarkers(vis, mc, mi)
        if ci is not None:
            cv2.aruco.drawDetectedCornersCharuco(vis, cc, ci, (0, 0, 255))
        out = f"{outdir}\\det_{path.split(chr(92))[-1]}"
        cv2.imwrite(out, vis)
        print("Debugbild:", out)


if __name__ == "__main__":
    main(sys.argv[2:], sys.argv[1])
