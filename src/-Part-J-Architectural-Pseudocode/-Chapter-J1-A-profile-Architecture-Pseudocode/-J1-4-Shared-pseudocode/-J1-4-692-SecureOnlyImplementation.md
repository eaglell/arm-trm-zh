##### ​J1.4.692 SecureOnlyImplementation

##### J1.4.692 SecureOnlyImplementation

<div>

    // SecureOnlyImplementation()
    // ==========================
    // Returns TRUE if the security state is always Secure for this implementation.
    readonly func SecureOnlyImplementation() => boolean
    begin
        return IsFeatureImplemented(FEAT_Secure) && !HaveEL(EL3);
    end;

</div>
