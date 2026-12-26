##### ​J1.2.142
AArch64_TakeDelegatedSErrorException

##### J1.2.142 AArch64_TakeDelegatedSErrorException

<div>

    // AArch64_TakeDelegatedSErrorException()
    // ======================================
    noreturn func AArch64_TakeDelegatedSErrorException()
    begin
        assert (IsFeatureImplemented(FEAT_E3DSE) && PSTATE.EL != EL3 &&
                EffectiveSCR_EL3_EnDSE() == ‘1’ && SCR_EL3().DSE == ‘1’);
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer{} = 0x180;
        var except : ExceptionRecord = ExceptionSyndrome(Exception_SError);
        var target_el : bits(2);
        var dsei_masked : boolean;
        (dsei_masked, target_el)  = AArch64_DelegatedSErrorTarget();
        assert !dsei_masked;
        except.syndrome.iss[24]   = VSESR_EL3().IDS;
        except.syndrome.iss[23:0] = VSESR_EL3().ISS;
        ClearPendingDelegatedSError();
        AArch64_TakeException(target_el, except, preferred_exception_return, vect_offset);
    end;

</div>
