##### ​J1.4.241
ClearPendingDelegatedSError

##### J1.4.241 ClearPendingDelegatedSError

<div>

    // ClearPendingDelegatedSError()
    // =============================
    // Clear a pending delegated SError exception.
    func ClearPendingDelegatedSError()
    begin
        assert IsFeatureImplemented(FEAT_E3DSE);
        SCR_EL3().DSE = ‘0’;
    end;

</div>
