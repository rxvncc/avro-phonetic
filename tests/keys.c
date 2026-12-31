/* Replay ASCII keys and compare the exact UTF-8 text committed on Space.
 * The runner supplies an isolated home containing only the layout under test. */
#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <m17n.h>
#include <stdlib.h>
#include <string.h>

static int check(MInputMethod *im, const char *keys, const char *expected)
{
    MInputContext *ic = minput_create_ic(im, NULL);
    if (!ic) return 1;
    MText *result = mtext();
    const char *p = keys;
    for (;;) {
        int done = !*p;
        int backspace = strncmp(p, "<BS>", 4) == 0;
        char key[] = {done ? ' ' : *p, 0};
        MSymbol sym = msymbol(backspace ? "BackSpace" : key);
        MText *chunk = mtext();
        int unhandled = !minput_filter(ic, sym, NULL)
                        && minput_lookup(ic, sym, NULL, chunk) < 0;
        mtext_cat(result, chunk);
        m17n_object_unref(chunk);
        if (unhandled && backspace) {
            int len = mtext_len(result);
            if (len) mtext_del(result, len - 1, len);
        } else if (unhandled) {
            mtext_cat_char(result, key[0]);
        }
        if (done) break;
        p += backspace ? 4 : 1;
    }

    int len = mtext_len(result);
    int committed = len && mtext_ref_char(result, len - 1) == ' ' && !mtext_len(ic->preedit);
    if (committed) mtext_del(result, len - 1, len);
    MText *want = mconv_decode_buffer(Mcoding_utf_8, (const unsigned char *)expected,
                                     (int)strlen(expected));
    int failed = !committed || !want || mtext_cmp(result, want) != 0;
    if (failed) {
        fprintf(stderr, "%s: expected %s, got", keys, expected);
        for (int i = 0; i < mtext_len(result); ++i)
            fprintf(stderr, " U+%04X", mtext_ref_char(result, i));
        if (!committed) fprintf(stderr, " (Space did not finish composition)");
        fputc('\n', stderr);
    }
    if (want) m17n_object_unref(want);
    m17n_object_unref(result);
    minput_destroy_ic(ic);
    return failed;
}

int main(void)
{
    M17N_INIT();
    MInputMethod *im = minput_open_im(msymbol("bn"), msymbol("avro-phonetic"), NULL);
    if (!im) {
        fputs("Cannot load bn-avro-phonetic. Check m17n-lib and m17n-db.\n", stderr);
        return 1;
    }
    size_t size = 0;
    char *line = NULL;
    int count = 0, failed = 0;
    while (getline(&line, &size, stdin) >= 0) {
        line[strcspn(line, "\r\n")] = 0;
        if (!*line || line[0] == '#') continue;
        char *tab = strchr(line, '\t');
        if (!tab || strchr(tab + 1, '\t')) {
            fprintf(stderr, "Malformed fixture: %s\n", line);
            return 1;
        }
        *tab = 0;
        failed += check(im, line, tab + 1);
        ++count;
    }
    printf("%d/%d m17n cases passed\n", count - failed, count);
    free(line);
    minput_close_im(im);
    M17N_FINI();
    return failed || !count || ferror(stdin);
}
