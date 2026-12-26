##### ​J1.4.121 PMUCaptureEventAllowed

##### J1.4.121 PMUCaptureEventAllowed

<div>

    // PMUCaptureEventAllowed()
    // ========================
    // Returns TRUE if PMU Capture events are allowed, and FALSE otherwise.
    func PMUCaptureEventAllowed() => boolean
    begin
        if !IsFeatureImplemented(FEAT_PMUv3_SS) || !HaveAArch64() then
            return FALSE;
        end;
        if !PMUCaptureEventEnabled() || OSLockStatus() then
            return FALSE;
        elsif HaveEL(EL3) && MDCR_EL3().PMSSE != ‘01’ then
            return MDCR_EL3().PMSSE == ‘11’;
        elsif HaveEL(EL2) && MDCR_EL2().PMSSE != ‘01’ then
            return MDCR_EL2().PMSSE == ‘11’;
        else
            var pmsse_el1 : bits(2) = PMECR_EL1().SSE;
            if pmsse_el1 == ‘01’ then            // Reserved value
                var c : Constraint;
                (c, pmsse_el1) = ConstrainUnpredictableBits{2}(Unpredictable_RESPMSSE);
                assert c IN {Constraint_DISABLED, Constraint_UNKNOWN};
                if c == Constraint_DISABLED then pmsse_el1 = ‘00’; end;
                // Otherwise the value returned by ConstrainUnpredictableBits must be
                // a non-reserved value
            end;
            return pmsse_el1 == ‘11’;
        end;
    end;

</div>
