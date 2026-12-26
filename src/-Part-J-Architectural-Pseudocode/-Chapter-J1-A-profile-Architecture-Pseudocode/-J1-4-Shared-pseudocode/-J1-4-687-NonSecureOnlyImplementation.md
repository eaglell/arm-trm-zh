##### ​J1.4.687
NonSecureOnlyImplementation

##### J1.4.687 NonSecureOnlyImplementation

<div>

    // NonSecureOnlyImplementation()
    // =============================
    // Returns TRUE if the security state is always Non-secure for this implementation.
    readonly func NonSecureOnlyImplementation() => boolean
    begin
        return !IsFeatureImplemented(FEAT_Secure) && !HaveEL(EL3);
    end;

</div>
