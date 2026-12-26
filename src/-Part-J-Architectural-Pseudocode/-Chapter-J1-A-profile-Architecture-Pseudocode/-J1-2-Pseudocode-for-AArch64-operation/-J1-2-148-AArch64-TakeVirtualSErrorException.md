##### ​J1.2.148
AArch64_TakeVirtualSErrorException

##### J1.2.148 AArch64_TakeVirtualSErrorException

<div>

    // AArch64_TakeVirtualSErrorException()
    // ====================================
    noreturn func AArch64_TakeVirtualSErrorException()
    begin
        assert PSTATE.EL IN {EL0, EL1} && EL2Enabled();
        // Virtual SError enabled if TGE==0 and AMO==1 or TMEA==1
        assert (HCR_EL2().TGE == ‘0’ &&
                (HCR_EL2().AMO == ‘1’ || (IsHCRXEL2Enabled() && HCRX_EL2().TMEA == ‘1’)));
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer                 = 0x180;
        var except : ExceptionRecord              = ExceptionSyndrome(Exception_SError);
        if IsFeatureImplemented(FEAT_RAS) then
            except.syndrome.iss[24]   = VSESR_EL2().IDS;
            except.syndrome.iss[23:0] = VSESR_EL2().ISS;
        else
            let syndrome : bits(25)       = ImpDefBits{25}(“Virtual SError syndrome”);
            let impdef_syndrome : boolean = syndrome[24] == ‘1’;
            if impdef_syndrome then except.syndrome.iss = syndrome; end;
        end;
        ClearPendingVirtualSError();
        AArch64_TakeException(EL1, except, preferred_exception_return, vect_offset);
    end;

</div>
