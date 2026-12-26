##### ​J1.2.360 MismatchedMemCpyException

##### J1.2.360 MismatchedMemCpyException

<div>

    // MismatchedMemCpyException()
    // ===========================
    // Generates an exception for a CPY* instruction if the version
    // is inconsistent with the state of the call.
    noreturn func MismatchedMemCpyException(memcpy : CPYParams, options : bits(4),
                                            formatoption : bits(2))
    begin
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer                 = 0x0;
        let target_el : bits(2)                   = MismatchedCpySetTargetEL();
        var except : ExceptionRecord = ExceptionSyndrome(Exception_MemCpyMemSet);
        except.syndrome.iss[24]    = ‘0’;
        except.syndrome.iss[23]    = ‘0’;
        except.syndrome.iss[22:19] = options;
        except.syndrome.iss[18]    = if memcpy.stage == MOPSStage_Epilogue then ‘1’ else ‘0’;
        except.syndrome.iss[17:16] = formatoption;
        // exception.syndrome[15] is RES0.
        except.syndrome.iss[14:10] = memcpy.d[4:0];
        except.syndrome.iss[9:5]   = memcpy.s[4:0];
        except.syndrome.iss[4:0]   = memcpy.n[4:0];
        AArch64_TakeException(target_el, except, preferred_exception_return, vect_offset);
    end;

</div>
