from pathlib import Path
text=Path('question.html').read_text('utf-8-sig')
start=text.index('const deckStore = loadDeckStore();')
end=text.index('applyDeckOrder();')+len('applyDeckOrder();')
old=text[start:end]
new="""
      const deckStore = loadDeckStore();

      const rawDecks = [
        ...(deckStore.image || []).map((deck) => ({ ...deck, format: \"image\" })),
        ...(deckStore.text || []).map((deck) => ({ ...deck, format: \"text\" })),
      ];

      const legacyDeck = loadLegacyDeck();
      if (legacyDeck) {
        rawDecks.push({
          ...legacyDeck,
          id: legacyDeck.id || \"legacyDeck\",
          format: legacyDeck.format === \"text\" ? \"text\" : \"image\",
        });
      }

      const sanitizeDeck = (deck) => {
        if (!deck || typeof deck !== \"object\") return null;
        const deckId = deck.id || `${deck.format}_${{}}`.format('placeholder')
