##### ​J1.2.361 MismatchedMemSetException

##### J1.2.361 MismatchedMemSetException

<div>

    // MismatchedMemSetException()
    // ===========================
    // Generates an exception for a SET* instruction if the version
    // is inconsistent with the state of the call.
    noreturn func MismatchedMemSetException(memset : SETParams, options : bits(2),
                                            formatoption : bits(2))
    begin
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x0;
        let target_el : bits(2) = MismatchedCpySetTargetEL();
        var except : ExceptionRecord = ExceptionSyndrome(Exception_MemCpyMemSet);
        except.syndrome.iss[24]    = ‘1’;
        except.syndrome.iss[23]    = if memset.is_setg then ‘1’ else ‘0’;
        // exception.syndrome[22:21] is RES0.
        except.syndrome.iss[20:19] = options;
        except.syndrome.iss[18]    = if memset.stage == MOPSStage_Epilogue then ‘1’ else ‘0’;
        except.syndrome.iss[17:16] = formatoption;
        // exception.syndrome[15] is RES0.
        except.syndrome.iss[14:10] = memset.d[4:0];
        except.syndrome.iss[9:5]   = memset.s[4:0];
        except.syndrome.iss[4:0]   = memset.n[4:0];
        AArch64_TakeException(target_el, except, preferred_exception_return, vect_offset);
    end;

</div>
