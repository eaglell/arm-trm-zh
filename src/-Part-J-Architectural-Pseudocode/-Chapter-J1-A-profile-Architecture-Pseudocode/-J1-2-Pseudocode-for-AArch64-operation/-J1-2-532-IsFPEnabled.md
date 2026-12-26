##### ​J1.2.532 IsFPEnabled

##### J1.2.532 IsFPEnabled

<div>

    // IsFPEnabled()
    // =============
    // Returns TRUE if accesses to the Advanced SIMD and floating-point
    // registers are enabled at the target exception level in the current
    // execution state and FALSE otherwise.
    func IsFPEnabled(el : bits(2)) => boolean
    begin
        if ELUsingAArch32(el) then
            return AArch32_IsFPEnabled(el);
        else
            return AArch64_IsFPEnabled(el);
        end;
    end;

</div>
