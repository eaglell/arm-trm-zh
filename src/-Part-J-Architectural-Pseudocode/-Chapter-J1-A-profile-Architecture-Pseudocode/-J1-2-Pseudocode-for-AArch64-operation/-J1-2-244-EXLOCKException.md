##### ​J1.2.244 EXLOCKException

##### J1.2.244 EXLOCKException

<div>

    // EXLOCKException()
    // =================
    // Handle an EXLOCK exception condition.
    noreturn func EXLOCKException()
    begin
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x0;
        var except : ExceptionRecord = ExceptionSyndrome(Exception_GCSFail);
        except.syndrome.iss[24] = ‘0’;
        except.syndrome.iss[23:20] = ‘0001’;
        except.syndrome.iss[19:0] = Zeros{20};
        AArch64_TakeException(PSTATE.EL, except, preferred_exception_return, vect_offset);
    end;

</div>
