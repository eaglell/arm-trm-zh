##### ​J1.2.528 HaveSVE2FP8FMA

##### J1.2.528 HaveSVE2FP8FMA

<div>

    // HaveSVE2FP8FMA()
    // ================
    // Returns TRUE if SVE2 FP8 multiply-accumulate to half-precision and single-precision
    // instructions are implemented, FALSE otherwise.
    func HaveSVE2FP8FMA() => boolean
    begin
        return ((IsFeatureImplemented(FEAT_SVE2) && IsFeatureImplemented(FEAT_FP8FMA)) ||
                IsFeatureImplemented(FEAT_SSVE_FP8FMA));
    end;

</div>
