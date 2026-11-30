+++
title = "000 विश्वासो वासुकिजः (Vishvas Vasuki)"
+++
[[विश्वासो वासुकिजः (Vishvas Vasuki)	2024-02-15, 13:57:06 [Source](https://groups.google.com/g/shabda-shAstram/c/5SBNmefQwcg)]]

Very useful - just looked up [जिज्ञास](https://ambuda-org.github.io/vidyullekha/?tab=dhatu&dhatu=09.0043&sanadi=6&activePada=%7B%22text%22%3A%22jijYAsA%22%2C%22type%22%3A%22krdanta%22%2C%22args%22%3A%7B%22dhatu%22%3A%7B%22code%22%3A%2209.0043%22%2C%22upadesha%22%3A%22jYA%5C%5C%22%2C%22upadeshaQuery%22%3A%22jYA%22%2C%22artha%22%3A%22avaboDane%22%7D%2C%22krt%22%3A0%2C%22upasarga%22%3Anull%2C%22sanadi%22%3A%226%22%7D%7D)ा because someone asked.

  

  

On Mon, 4 Dec 2023 at 08:08, Arun \<[aru...@gmail.com]()\> wrote:  

> (Please don't cross-post to *samskrita* or *bvparishat* yet, as I
> would like to improve the UI and presentation first. Other lists are
> fine.)
>
>   
>
> नमो वः,
>
>   
>
> I'm pleased to share a major update to *vidyut-prakriya*, our Paninian
> word generator.  
>
>   
>
> My goal with *vidyut-prakriya* is to provide a comprehensive word list
> for the next generation of Sanskrit software. It is ideal for any
> programmer who needs:
>
>   
>
> \- a large list of well-formed Sanskrit words, including variant
> forms  
>
> \- deep grammatical analysis for different Sanskrit words
>
> \- the ability to quickly analyze a Sanskrit text for spelling
> mistakes, padaccheda, etc.  
>
>   
>
> **Code and demos**  
>
> You can find our source code
> [here](https://github.com/ambuda-org/vidyut/tree/main/vidyut-prakriya)
> and a demo of *vidyut-prakriya*
> [here](https://ambuda-org.github.io/vidyullekha/). The web demo is
> more limited than our underlying Rust code since we still need to
> update the WebAssembly bindings.
>
>   
>
> **Rule coverage**  
>
> *vidyut-prakriya* supports around 2100 rules of the Ashtadhyayi. These
> rules span nearly all sections of the text and includes some level of
> support for:
>
>   
>
> \- tinantas (very strong support)  
>
> \- subantas (very strong)
>
> \- sanAdi-pratyayas (strong)
>
> \- krdantas (strong)
>
> \- strI-pratyayas (strong)
>
> \- taddhitantas (strong)  
>
> \- samasas (moderate)
>
> \- accent (moderate)  
>
>   
>
> **Quality**
>
> Our code runs against an extensive[test
> suite](https://github.com/ambuda-org/vidyut/tree/main/vidyut-prakriya)
> of examples from the Kashika Vrtti and the Siddhanta Kaumudi. Are
> there bugs? Yes, and we know where most of them are due to our test
> suite (look for the *\#\[ignore\]* annotation for tests with at least
> one unsupported word.) Happily, the number of bugs here is decreasing
> over time.  
>
>   
>
> **Performance**  
>
> Our code is highly performant and generates around 50,000 forms per
> thread on my laptop. It has strong support for optional forms as well.
> That said, we think there's room to further improve the performance
> here.  
>
>   
>
> **Next steps**
>
> There's more work to do, but our next step now is to incorporate
> *vidyut-prakriya*'s code into the dictionary interface on
> [ambuda.org](http://ambuda.org) as a partial showcase of what this
> technology is for.  
>
>   
>
> **How to help**
>
> Please reply here if you want to use *vidyut-prakriya*'s data in your
> app. We're currently working with the *indic-dict* project to
> incorporate our data into offline dictionary files.
>
>   
>
> If you know पाणिनीयव्याकरण well, please also [let us
> know](https://github.com/ambuda-org/vidyut/issues) what mistakes you
> see and (if possible) how we should fix them.
>
>   
>
> Arun  
>
>   
>
> --  
> You received this message because you are subscribed to the Google
> Groups "sanskrit-programmers" group.  
> To unsubscribe from this group and stop receiving emails from it, send
> an email to [sanskrit-program...@googlegroups.com]().  
> To view this discussion on the web visit
> [https://groups.google.com/d/msgid/sanskrit-programmers/CAEuw%2BB8AeX9cerA9Nf6Z%2BYQ3VoP57CzpMoW_a-ECgQBfX1X_Gg%40mail.gmail.com](https://groups.google.com/d/msgid/sanskrit-programmers/CAEuw%2BB8AeX9cerA9Nf6Z%2BYQ3VoP57CzpMoW_a-ECgQBfX1X_Gg%40mail.gmail.com?utm_medium=email&utm_source=footer).  

  

  

--   

--  
Vishvas /विश्वासः  
  
