##### ​J1.2.46 TakeProfilingException

##### J1.2.46 TakeProfilingException

<div>

    // TakeProfilingException()
    // ========================
    // Takes a Profiling exception.
    noreturn func TakeProfilingException(target_el : bits(2), fsc : bits(5), synchronous : boolean)
    begin
        var except : ExceptionRecord = ExceptionSyndrome(Exception_Profiling);
        except.syndrome.iss[5:1] = fsc;
        if synchronous then
            except.syndrome.iss[0] = ‘1’;
        end;
        let preferred_exception_return : bits(64) = ThisInstrAddr{64}();
        let vect_offset : integer = 0x0;
        AArch64_TakeException(target_el, except, preferred_exception_return, vect_offset);
    end;

</div>
