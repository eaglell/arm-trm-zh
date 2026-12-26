##### ​J1.2.258 GCSSTRTrapException

##### J1.2.258 GCSSTRTrapException

<div>

    // GCSSTRTrapException()
    // =====================
    // Handle a trap on GCSSTR instruction condition.
    noreturn func GCSSTRTrapException(target_el : bits(2))
    begin
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x0;
        var except : ExceptionRecord = ExceptionSyndrome(Exception_GCSFail);
        except.syndrome.iss[24]      = ‘0’;
        except.syndrome.iss[23:20]   = ‘0010’;
        except.syndrome.iss[19:15]   = ‘00000’;
        except.syndrome.iss[14:10]   = ThisInstr()[9:5];
        except.syndrome.iss[9:5]     = ThisInstr()[4:0];
        except.syndrome.iss[4:0]     = ‘00000’;
        AArch64_TakeException(target_el, except, preferred_exception_return, vect_offset);
    end;

</div>
