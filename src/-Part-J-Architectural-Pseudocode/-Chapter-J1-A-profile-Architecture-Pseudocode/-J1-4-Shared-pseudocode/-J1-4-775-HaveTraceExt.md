##### ​J1.4.775 HaveTraceExt

##### J1.4.775 HaveTraceExt

<div>

    // HaveTraceExt()
    // ==============
    // Returns TRUE if Trace functionality as described by the Trace Architecture
    // is implemented.
    readonly func HaveTraceExt() => boolean
    begin
        return IsFeatureImplemented(FEAT_ETE) || IsFeatureImplemented(FEAT_ETMv4);
    end;

</div>
