# Figure captions

## Figure 1

Figure 1. Earth's geoid undulation $N$ (height of the geoid above the WGS84 ellipsoid, metres) synthesised from EGM2008 at four spherical-harmonic truncation degrees $\ell_{\max}\in\{10, 30, 90, 360\}$. All panels share the diverging colour scale ($\pm110$ m, centred at zero); degrees 0--1 are removed. Coarse truncations capture only continental-scale undulations, while successive degrees add progressively finer structure.

## Figure 2

Figure 2. Relative $L^2(S^2)$ reconstruction error $\varepsilon(\ell_{\max})=\lVert f-S_{\ell_{\max}}f\rVert/\lVert f\rVert$ (area-weighted, log--log) for the EGM2008 geoid and the IGRF-13 radial field $B_r$. The error is the exact area-weighted Parseval ratio, so each curve is deterministic; the legend gives the decay exponent $\hat{p}=(1-\alpha)/2$ from a weighted fit of the degree-variance spectrum, with its standard error. Black dashed lines are the $\varepsilon$-OLS cross-check fits; squares mark where $\varepsilon$ crosses 10, 5 and 1%. The magnetic field decays far more steeply and is intrinsically limited to $\ell\le13$.

## Figure 3

Figure 3. Degree-variance power spectra. (a) EGM2008 geoid degree variance $\sigma_\ell^2$ (m$^2$) versus degree $\ell$ (log--log); power decreases slowly, approximately following Kaula's rule, so much signal lives at high degree. (b) IGRF-13 main-field Lowes--Mauersberger spectrum $R_\ell=(\ell+1)\sum_m(g_\ell^{m2}+h_\ell^{m2})$ (nT$^2$); the degree-1 dipole dominates and power falls steeply to the model limit $\ell=13$. These shapes explain the contrasting truncation-error decay in Figure 2.

## Figure 4

Figure 4. Accuracy/compression trade-off. Relative error $\varepsilon$ versus the number of coefficients retained $N=(\ell_{\max}+1)^2$ (absolute storage cost; both axes log); the compression ratio is $N/(\ell_{\mathrm{ref}}+1)^2$ relative to the reference ($\ell_{\mathrm{ref}}=360$ gravity, 13 magnetic). Squares mark the 15/10/5/2.5/1% error levels. In absolute terms the IGRF-13 main field is far cheaper -- about 49 coefficients reach 1% error versus roughly 37249 for the geoid -- because it is intrinsically band-limited to $\ell\le13$; the crustal field (secondary) compresses poorly (it needs nearly all of its coefficients).

## Figure 5

Figure 5. Spatial pattern of the geoid signal lost by spectral truncation. Residual $N_{\mathrm{ref}}-N_{\ell_{\max}}$ (m) between the reference EGM2008 geoid ($\ell_{\mathrm{ref}}=360$) and its truncation at $\ell_{\max}=38$, the degree where the relative error reaches about 5%. The discarded short-wavelength power is visibly organised along tectonically active plate boundaries -- subduction zones and trenches (e.g.\ the Andes, Indonesia, the western Pacific) and active orogens such as the Himalaya -- where short-wavelength geoid anomalies are largest because the supporting masses are only partially isostatically compensated. We report this spatial association qualitatively and do not quantify a geoid--topography correlation here.

