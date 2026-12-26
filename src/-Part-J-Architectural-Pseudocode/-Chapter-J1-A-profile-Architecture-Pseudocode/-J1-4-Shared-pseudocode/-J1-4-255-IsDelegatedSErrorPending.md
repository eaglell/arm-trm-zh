##### ​J1.4.255 IsDelegatedSErrorPending

##### J1.4.255 IsDelegatedSErrorPending

<div>

    // IsDelegatedSErrorPending()
    // ==========================
    // Return TRUE if a delegated SError exception is pending.
    func IsDelegatedSErrorPending() => boolean
    begin
        return SCR_EL3().DSE == ‘1’;
    end;

</div>
