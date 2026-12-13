import pathlib,json,subprocess,sys
import numpy as np
R=pathlib.Path('$HOME/Downloads/ai视频');sample=pathlib.Path(sys.argv[1]);ff=str(R/'runtime/bin/ffmpeg');start=788/30;dur=318/30
args=['-hide_banner','-loglevel','error','-threads','1']
def pcm(path,cut=False):
 q=[ff]+args+(['-ss',str(start)] if cut else [])+['-i',str(path),'-t',str(dur),'-vn','-ar','16000','-ac','1','-f','f32le','-']
 return np.frombuffer(subprocess.check_output(q),dtype='<f4').astype(np.float64)
a=pcm(R/'production/media/voice-master.wav',True);b=pcm(sample);n=min(len(a),len(b));a=a[:n];b=b[:n];a-=a.mean();b-=b.mean();N=1<<(2*n-1).bit_length();c=np.fft.irfft(np.fft.rfft(a,N)*np.conj(np.fft.rfft(b,N)),N);lags=np.arange(-1600,1601);peak=int(lags[np.argmax(c[lags%N])]);corr=float(np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b)));result={'sample':str(sample),'reference':'production/media/voice-master.wav','expected_source_start_seconds':start,'expected_duration':dur,'compared_samples':n,'samplerate':16000,'zero_lag_correlation':corr,'best_lag_ms':peak/16,'decoded_rms_dbfs':float(20*np.log10(np.sqrt(np.mean(b*b))+1e-12)),'interpretation':'Signal alignment only; does not prove perceptual listening, rhythm or aesthetic review'}
(sample.parent/'audio-signal-alignment.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps(result,ensure_ascii=False))
