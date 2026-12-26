##### ​J1.4.462 IsSIMDFPAccess

##### J1.4.462 IsSIMDFPAccess

<div>

    // IsSIMDFPAccess()
    // ================
    // Return TRUE if access is SIMD&FP.
    func IsSIMDFPAccess(accdesc : AccessDescriptor) => boolean
    begin
        return accdesc.acctype == AccessType_ASIMD;
    end;

</div>
