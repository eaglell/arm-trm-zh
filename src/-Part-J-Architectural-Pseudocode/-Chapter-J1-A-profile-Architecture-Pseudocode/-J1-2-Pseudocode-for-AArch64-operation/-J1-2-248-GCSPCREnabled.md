##### ​J1.2.248 GCSPCREnabled

##### J1.2.248 GCSPCREnabled

<div>

    // GCSPCREnabled()
    // ===============
    // Returns TRUE if the Guarded Control Stack is PCR enabled
    // at the provided Exception level.
    func GCSPCREnabled(el : bits(2)) => boolean
    begin
        return GCSPCRSelected(el) && GCSEnabled(el);
    end;

</div>
