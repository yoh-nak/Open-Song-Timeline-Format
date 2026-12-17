// SPDX-License-Identifier: MIT
// Windows .NET Framework example. Read only mono PCM16 from stdin.
using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Speech.AudioFormat;
using System.Speech.Recognition;
using System.Text;
using System.Threading;
using System.Web.Script.Serialization;

internal static class SpeechProvider {
    static object Phrase(RecognitionResult result) {
        var words = new List<object>();
        foreach (RecognizedWordUnit word in result.Words) {
            var part = result.GetAudioForWordRange(word, word);
            words.Add(new { text = word.Text, startTicks = part.AudioPosition.Ticks,
                durationTicks = part.Duration.Ticks, confidence = word.Confidence });
        }
        using (var audio = new MemoryStream()) {
            result.Audio.WriteToAudioStream(audio);
            return new { text = result.Text, pcm = Convert.ToBase64String(audio.ToArray()), words };
        }
    }

    static int Main(string[] args) {
        try {
            int rate = int.Parse(args[0], CultureInfo.InvariantCulture);
            var culture = CultureInfo.GetCultureInfo(args[1]);
            using (var input = new MemoryStream())
            using (var engine = new SpeechRecognitionEngine(culture))
            using (var done = new ManualResetEvent(false)) {
                Console.OpenStandardInput().CopyTo(input);
                input.Position = 0;
                engine.LoadGrammar(new DictationGrammar());
                engine.SetInputToAudioStream(input, new SpeechAudioFormatInfo(
                    rate, AudioBitsPerSample.Sixteen, AudioChannel.Mono));
                var phrases = new List<object>();
                Exception failure = null;
                engine.SpeechRecognized += (sender, e) => {
                    try { phrases.Add(Phrase(e.Result)); }
                    catch (Exception error) { failure = error; }
                };
                engine.RecognizeCompleted += (sender, e) => {
                    if (e.Error != null) failure = e.Error;
                    if (e.Cancelled) failure = new OperationCanceledException();
                    done.Set();
                };
                engine.RecognizeAsync(RecognizeMode.Multiple);
                if (!done.WaitOne(TimeSpan.FromSeconds(120))) throw new TimeoutException();
                if (failure != null) throw failure;
                var json = new JavaScriptSerializer { MaxJsonLength = 16000000 };
                Console.OutputEncoding = new UTF8Encoding(false);
                Console.Write(json.Serialize(new { engine = engine.RecognizerInfo.Id,
                    language = engine.RecognizerInfo.Culture.Name, phrases }));
            }
            return 0;
        } catch (Exception error) {
            Console.Error.WriteLine(error.Message);
            return 1;
        }
    }
}
